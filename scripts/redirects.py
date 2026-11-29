#!/usr/bin/env python3
"""Writes the pages at the root of the site: index.html (browser language -> en/ or fr/) and redirections from the
URLs of the former Sphinx documentation, so that existing links (README, papers, ...) keep working.
usage: scripts/redirects.py <site dir>"""
import os
import sys

site = sys.argv[1]

ROOT = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>exaDEM documentation</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>
  var lang = "en";
  try { lang = localStorage.getItem("exadem-doc-lang") || ""; } catch (e) { lang = ""; }
  if (lang !== "en" && lang !== "fr") {
    lang = (navigator.language || "en").toLowerCase().indexOf("fr") === 0 ? "fr" : "en";
  }
  window.location.replace(lang + "/index.html" + window.location.hash);
</script>
</head>
<body>
<p><a href="en/index.html">exaDEM documentation (English)</a> &middot; <a href="fr/index.html">Documentation exaDEM (français)</a></p>
</body>
</html>
"""

REDIRECT = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>exaDEM documentation</title>
<meta http-equiv="refresh" content="0; url={target}">
<link rel="canonical" href="{target}">
</head>
<body><p>This page has moved: <a href="{target}">{target}</a>.</p></body>
</html>
"""

# former Sphinx page -> new English page
OLD = {
    "project_exaDEM/Overview.html": "Overview/overview.html",
    "project_exaDEM/Installation.html": "BuildInstall/index.html",
    "project_exaDEM/Test_cases.html": "Tutorials/index.html",
    "project_exaDEM/Tutorial.html": "Tutorials/hexapod_drum.html",
    "project_exaDEM/Public_examples.html": "Tutorials/public_examples.html",
    "project_exaDEM/Python_pre_post_processing_tk.html": "User/Python/index.html",
    "project_exaDEM/user_guide/user_guide.html": "User/index.html",
    "project_exaDEM/user_guide/spheres.html": "User/Particles/spheres.html",
    "project_exaDEM/user_guide/polyhedra.html": "User/Particles/polyhedra.html",
    "project_exaDEM/user_guide/fields.html": "User/Particles/fields.html",
    "project_exaDEM/user_guide/force_field.html": "User/ForceField/index.html",
    "project_exaDEM/user_guide/fragmentation.html": "User/Fragmentation/index.html",
    "project_exaDEM/user_guide/numerical_scheme.html": "User/NumericalScheme/index.html",
    "project_exaDEM/user_guide/barostat.html": "User/Barostat/index.html",
    "project_exaDEM/user_guide/drivers.html": "User/Drivers/index.html",
    "project_exaDEM/user_guide/IO.html": "User/IO/index.html",
    "project_exaDEM/user_guide/post_processings.html": "User/PostProcessing/index.html",
    "project_exaDEM/user_guide/extern_packages.html": "User/External/index.html",
    "project_exaDEM/developer_guide/developer_guide.html": "Developer/index.html",
    "project_exaDEM/developer_guide/changelog.html": "Overview/releases.html",
    "project_exaDEM/developer_guide/parallelization.html": "Developer/parallelization.html",
    "project_exaDEM/developer_guide/classifier.html": "Developer/classifier.html",
    "project_exaDEM/developer_guide/contributing_guide.html": "Developer/contributing.html",
    "project_exaDEM/developer_guide/contributors.html": "About/index.html",
    "project_exaNBody/index.html": "References/index.html",
    "project_exaNBody/adastra.html": "BuildInstall/running.html",
    "_static/exadem-1-2-2.pdf": None,
}

with open(os.path.join(site, "index.html"), "w") as f:
    f.write(ROOT)
for old, new in OLD.items():
    if new is None:
        continue
    depth = old.count("/")
    target = "../" * depth + "en/" + new
    path = os.path.join(site, old)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(REDIRECT.format(target=target))
# the PDF of the former documentation is linked from the exaDEM README: keep it at its old URL
os.makedirs(os.path.join(site, "_static"), exist_ok=True)
pdf = os.path.join(site, "_static", "exadem-1-2-2.pdf")
if os.path.lexists(pdf):
    os.remove(pdf)
os.symlink("../en/_static/exadem-1-2-2.pdf", pdf)
print("wrote root index.html and %d redirections" % sum(1 for v in OLD.values() if v))
