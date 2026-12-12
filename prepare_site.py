"""Prepare the Physics Motion Lab web release for a project Pages site."""

from pathlib import Path
import sys
from zipfile import ZipFile


def prepare(archive, destination):
    destination.mkdir(parents=True, exist_ok=False)
    with ZipFile(archive) as site:
        site.extractall(destination)

    for asset in ("index.html", "styles.css", "mark.svg", "src/app.mjs",
                  "question-packs/example.zip", "question-packs/all-questions.zip"):
        if not (destination / asset).is_file():
            raise ValueError(f"Web release is missing {asset}")


if __name__ == "__main__":
    archive, destination = map(Path, sys.argv[1:])
    prepare(archive, destination)
