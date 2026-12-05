#!/usr/bin/env python3
"""
prepare_site.py: collect the pages of the repository into build/docs/,
the input folder of MkDocs (see mkdocs.yml). The Markdown files stay
where they are, so the same pages work on GitHub and on the web site.

usage: python tools/prepare_site.py && mkdocs build --strict
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "build" / "docs"
CONTENT = ["README.md", "LICENSE.md", "howto", "tutorial", "data", "images/covers", "tools/sync_outputs.py"]
SKIP = shutil.ignore_patterns(".DS_Store", "__pycache__", "*.pdf")

shutil.rmtree(DOCS, ignore_errors=True)
for item in CONTENT:
    src, dst = ROOT / item, DOCS / item
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.is_dir():
        shutil.copytree(src, dst, ignore=SKIP)
    else:
        shutil.copy2(src, dst)
print(f"copied {len(CONTENT)} items into {DOCS.relative_to(ROOT)}")
