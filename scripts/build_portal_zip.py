"""Build the submission code.zip for the HackerRank portal.

Zips the contents of code/ with README.md, main.py, and requirements.txt directly
at the archive root (per the reference submission guides). Excludes the dataset,
virtualenvs, caches, and build artifacts.
"""

from __future__ import annotations

import os
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # project root
CODE = os.path.join(ROOT, "code")
OUT = os.path.join(ROOT, "code.zip")

EXCLUDE_DIRS = {"__pycache__", ".venv", "venv", "node_modules", ".git", "data"}
EXCLUDE_FILES = {".pyc", ".log", ".jsonl"}


def main() -> None:
    if os.path.exists(OUT):
        os.unlink(OUT)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        # Everything under code/ FLATTENED to zip root so the README's
        # `python main.py --dataset ../dataset` works directly after unzip:
        # main.py, README.md, requirements.txt, router/, evaluation/, tests/
        # must sit side-by-side at root. The walk writes each file exactly once.
        for root, dirs, files in os.walk(CODE):
            dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
            for f in files:
                if any(f.endswith(e) for e in EXCLUDE_FILES):
                    continue
                full = os.path.join(root, f)
                arc = os.path.relpath(full, CODE)  # <-- root of zip = code/
                z.write(full, arc)
    with zipfile.ZipFile(OUT) as z:
        names = z.namelist()
    print(f"code.zip: {len(names)} files -> {OUT}")
    for n in sorted(names):
        print("  ", n)
    assert not any(".env" == n or n.endswith("/.env") for n in names), "secret leaked!"
    assert "main.py" in names and "README.md" in names and "requirements.txt" in names


if __name__ == "__main__":
    main()
