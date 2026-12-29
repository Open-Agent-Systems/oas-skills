"""MIG-0001. Synthetic SQLite exercise with no external target option."""

from contextlib import closing, contextmanager
import hashlib
from pathlib import Path
import sqlite3
import tempfile

VERSION = "MIG-0001"
STEPS = (
    "ALTER TABLE bookmarks ADD COLUMN title_key TEXT",
    "UPDATE bookmarks SET title_key = lower(trim(title))",
)
DIGEST = "d7238a755bcd16155347ed07b5100d802270202800dadc47e1ec397ffca3d1a6"
ORIGINAL = [(1, " Python Guide "), (2, ""), (3, None), (4, "地图")]


class Hold(Exception):
    """The simulated operator must stop."""


def require(condition, reason):
    if not condition:
        raise Hold(reason)


@contextmanager
def blocked(reason):
    try:
        yield
    except Hold as error:
        if str(error) != reason:
            raise
        print("blocked", reason)
    else:
        raise RuntimeError(f"Expected hold: {reason}")


def titles(db):
    return db.execute("SELECT id, title FROM bookmarks ORDER BY id").fetchall()


def ledger(db):
    return db.execute("SELECT version, digest FROM applied ORDER BY version").fetchall()


def columns(db):
    return [row[1] for row in db.execute("PRAGMA table_info(bookmarks)")]


def verify(db, expected):
    require(columns(db) == ["id", "title", "title_key"], "schema drift")
    require(titles(db) == expected, "source changed")
    actual = db.execute("SELECT title_key FROM bookmarks ORDER BY id").fetchall()
    keys = [(None if title is None else title.strip().lower(),) for _, title in expected]
    require(actual == keys, "key mismatch")


def restore_probe(snapshot):
    with closing(sqlite3.connect(":memory:")) as probe:
        snapshot.backup(probe)
        require(probe.execute("PRAGMA integrity_check").fetchone() == ("ok",)
                and columns(probe) == ["id", "title"]
                and not ledger(probe) and titles(probe) == ORIGINAL, "restore failed")


def migrate(db, snapshot, *, approved=False, interrupt=False):
    require(approved, "missing approval")
    require(hashlib.sha256(";\n".join(STEPS).encode()).hexdigest() == DIGEST,
            "unexpected migration bytes")
    with db:
        try:
            db.execute("BEGIN IMMEDIATE")
        except sqlite3.OperationalError as error:
            if "locked" in str(error):
                raise Hold("concurrent writer") from error
            raise
        history = ledger(db)
        if history:
            require(history == [(VERSION, DIGEST)], "version conflict")
            verify(db, ORIGINAL)
            return "unchanged"
        require(columns(db) == ["id", "title"], "schema drift")
        restore_probe(snapshot)
        require(titles(db) == ORIGINAL, "snapshot stale")
        db.execute(STEPS[0])
        require(not interrupt, "interrupted")
        db.execute(STEPS[1])
        verify(db, ORIGINAL)
        db.execute("INSERT INTO applied VALUES (?, ?)", (VERSION, DIGEST))
    return "applied"


def restore(db, snapshot, watermark):
    # The fixture controls both connections and pauses writers during recovery.
    require((db.total_changes, db.execute("PRAGMA data_version").fetchone()) == watermark
            and titles(db) == titles(snapshot), "new writes")
    require(ledger(db) == [(VERSION, DIGEST)], "version conflict")
    verify(db, ORIGINAL)
    restore_probe(snapshot)
    snapshot.backup(db)


def exercise(db, peer, snapshot):
    db.executescript("""
        CREATE TABLE bookmarks(id INTEGER PRIMARY KEY, title TEXT);
        CREATE TABLE applied(version TEXT PRIMARY KEY, digest TEXT NOT NULL);
    """)
    with db:
        db.executemany("INSERT INTO bookmarks VALUES (?, ?)", ORIGINAL)
    db.backup(snapshot)
    with blocked("missing approval"):
        migrate(db, snapshot)
    with closing(sqlite3.connect(":memory:")) as bad:
        with blocked("restore failed"):
            migrate(db, bad, approved=True)
    with peer:
        peer.execute("BEGIN IMMEDIATE")
        with blocked("concurrent writer"):
            migrate(db, snapshot, approved=True)
    with blocked("interrupted"):
        migrate(db, snapshot, approved=True, interrupt=True)
    require(not ledger(db) and columns(db) == ["id", "title"]
            and titles(db) == ORIGINAL, "partial transaction")
    require(migrate(db, snapshot, approved=True) == "applied", "missing migration")
    require(migrate(db, snapshot, approved=True) == "unchanged", "unexpected replay")
    print(VERSION, DIGEST, "4 rows, retry unchanged")

    # Inject drift into a disposable fork of the accepted state.
    with closing(sqlite3.connect(":memory:")) as fork:
        db.backup(fork)
        with fork:
            fork.execute("UPDATE applied SET digest = 'different'")
        with blocked("version conflict"):
            migrate(fork, snapshot, approved=True)
        require(ledger(fork) == [(VERSION, "different")], "history overwritten")
    require(ledger(db) == [(VERSION, DIGEST)], "history changed")

    # Fallback while no new writes exist. This fixture has exactly one data table.
    watermark = db.total_changes, db.execute("PRAGMA data_version").fetchone()
    restore(db, snapshot, watermark)
    require(titles(db) == ORIGINAL and not ledger(db), "restore failed")
    require(migrate(db, snapshot, approved=True) == "applied", "missing migration")
    print("restore and reapply PASS")

    watermark = db.total_changes, db.execute("PRAGMA data_version").fetchone()
    with peer:
        peer.execute("UPDATE bookmarks SET title = 'Updated' WHERE id = 1")
        peer.execute("INSERT INTO bookmarks(id, title) VALUES (5, 'Python Notes')")
    with db:
        db.execute("INSERT INTO bookmarks VALUES (6, 'Python Tips', 'python tips')")
    current = [(1, "Updated"), *ORIGINAL[1:], (5, "Python Notes"), (6, "Python Tips")]
    require(titles(peer) == current, "legacy read failed")
    before_retry = db.total_changes
    with blocked("source changed"):
        migrate(db, snapshot, approved=True)
    require(db.total_changes == before_retry and titles(peer) == current
            and ledger(peer) == [(VERSION, DIGEST)], "unsafe retry")
    with blocked("new writes"):
        restore(db, snapshot, watermark)
    with blocked("key mismatch"):
        verify(db, current)
    # Mixed clients read titles until the final write fence repairs stale keys.
    with db:
        db.execute("BEGIN IMMEDIATE")
        require(ledger(db) == [(VERSION, DIGEST)], "version conflict")
        require(titles(db) == current, "unexpected delta")
        legacy = db.execute("SELECT id FROM bookmarks WHERE lower(title) LIKE '%python%' ORDER BY id")
        require(legacy.fetchall() == [(5,), (6,)], "legacy search")
        db.execute(STEPS[1])
        verify(db, current)
        result = db.execute("SELECT id FROM bookmarks WHERE title_key LIKE '%python%' ORDER BY id")
        require(result.fetchall() == [(5,), (6,)], "new search")
    verify(peer, current)
    print("6 rows, 1 edit, 2 inserts, search [5, 6], forward repair PASS")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent) as folder:
        path = Path(folder) / "demo.db"
        with closing(sqlite3.connect(path, timeout=0)) as db, \
                closing(sqlite3.connect(path, timeout=0)) as peer, \
                closing(sqlite3.connect(":memory:")) as snapshot:
            exercise(db, peer, snapshot)
