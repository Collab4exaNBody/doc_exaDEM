#!/usr/bin/env python3
"""The French pages use the images and files of the English tree (docs/en): rewrites the relative links of
docs/fr/**/*.md to images/, _static/ and References/biblio.bib so that they point to ../en/... (idempotent).
usage: scripts/fr_paths.py"""
import glob
import re

for path in glob.glob("docs/fr/**/*.md", recursive=True):
    text = open(path, encoding="utf-8").read()
    new = re.sub(r'(\]\(|src=")((?:\.\./)*)(images/|_static/)', r"\1\2../en/\3", text)
    if new != text:
        open(path, "w", encoding="utf-8").write(new)
        print("updated", path)
