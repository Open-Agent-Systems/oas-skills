"""Search a small, public fixture by title only."""

import sys

BOOKMARKS = (
    ("Python Guide", "https://example.org/guide"),
    ("城市地图", "https://example.org/python"),
    ("Python Notes", "https://example.org/notes"),
)


def search(query):
    term = query.strip().casefold()
    return [title for title, url in BOOKMARKS if term and term in title.casefold()]


if __name__ == "__main__":
    for match in search(sys.argv[1]):
        print(match)
