#!/usr/bin/env python3
"""Checks the local links, anchors and images of the built site.
usage: scripts/check_links.py site/en [site/fr ...]"""
import os
import re
import sys
from urllib.parse import unquote, urldefrag

errors = 0
ids_cache = {}


def ids_of(path):
    if path not in ids_cache:
        text = open(path, encoding="utf-8").read()
        ids_cache[path] = set(re.findall(r'\sid="([^"]+)"', text))
    return ids_cache[path]


for root in sys.argv[1:]:
    for dirpath, _, files in os.walk(root):
        for name in files:
            if not name.endswith(".html"):
                continue
            page = os.path.join(dirpath, name)
            text = open(page, encoding="utf-8").read()
            text = re.sub(r"<(script|nav)\b.*?</\1>", "", text, flags=re.S)  # skip navigation and scripts
            for attr, url in re.findall(r'\s(href|src)="([^"]+)"', text):
                if re.match(r"^(https?:|mailto:|data:|javascript:|/)", url):
                    continue
                target, frag = urldefrag(unquote(url))
                path = os.path.normpath(os.path.join(dirpath, target)) if target else page
                if not os.path.exists(path):
                    print("%s: missing %s" % (page, url))
                    errors += 1
                elif frag and path.endswith(".html") and frag not in ids_of(path):
                    print("%s: missing anchor %s" % (page, url))
                    errors += 1
print("%d broken link(s)" % errors)
sys.exit(1 if errors else 0)
