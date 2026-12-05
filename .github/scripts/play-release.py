"""Version and localized release notes shared by release creation and publication."""

import os
import re
import subprocess
import sys
from pathlib import Path


def parse_tag(tag):
    match = re.fullmatch(r"v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", tag)
    if not match:
        raise ValueError(f"Invalid release tag: {tag!r}")
    return tuple(map(int, match.groups()))


def version_code(version):
    major, minor, patch = version
    code = major * 1_000_000 + minor * 1_000 + patch
    if minor >= 1000 or patch >= 1000 or not 1 < code <= 2_100_000_000:
        raise ValueError("Version cannot be encoded as a new Google Play versionCode")
    return code


def next_version(tags, bump):
    # The first manual store release used versionName "1" and versionCode 1.
    latest = max([(1, 0, 0)] + [parse_tag(tag) for tag in tags])
    index = ("major", "minor", "patch").index(bump)
    version = latest[:index] + (latest[index] + 1,) + (0,) * (2 - index)
    return version, version_code(version)


def notes(directory, create):
    for locale, key in (("en-US", "NOTES_EN"), ("ru-RU", "NOTES_RU")):
        path = directory / f"whatsnew-{locale}"
        text = os.environ[key].replace(r"\n", "\n") if create else path.read_text(encoding="utf-8")
        text = text.strip()
        if not 1 <= len(text) <= 500:
            raise ValueError(f"{locale}: enter 1 to 500 characters")
        if create:
            path.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    operation, value = sys.argv[1:]
    if operation == "next":
        tags = subprocess.check_output(["git", "tag", "--list", "v[0-9]*.[0-9]*.[0-9]*"], text=True)
        version, code = next_version(tags.splitlines(), value)
        name = ".".join(map(str, version))
        print(f"tag=v{name}\nname={name}\ncode={code}")
    elif operation == "check-tag":
        version_code(parse_tag(value))
    elif operation in ("write-notes", "check-notes"):
        notes(Path(value), create=operation == "write-notes")
    else:
        sys.exit("Unknown operation")
