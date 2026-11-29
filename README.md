# exaDEM documentation

Sources of the [exaDEM](https://github.com/Collab4exaNBody/exaDEM) online documentation, in English and French, built
with [Zensical](https://zensical.org/) (same setup as [doc_hippoLBM](https://github.com/Collab4exaNBody/doc_hippoLBM)).

Online: <https://collab4exanbody.github.io/doc_exaDEM/> (`en/` and `fr/`, with a language selector in the header).

## Prerequisites

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Layout

| Path | Content |
| :--- | :--- |
| `docs/en/` | English pages, and the images (`docs/en/images/`) and static files shared by both languages |
| `docs/fr/` | French pages: same tree and same file names as `docs/en/` |
| `docs/files/` | copies of exaDEM configuration files and example decks, included in the pages with `--8<-- "docs/files/<file>"` |
| `scripts/nav.py` | navigation tree (English and French titles); writes `zensical.toml` and `zensical.fr.toml` from `scripts/zensical.template.toml` |
| `scripts/build.sh` | builds both languages and the root pages |
| `figures/` | TikZ sources of the classifier diagrams (`make png`) |

## Preview as you write

```bash
zensical serve                      # English only, http://localhost:8000
zensical serve -f zensical.fr.toml  # French only (images are served by the English build: build it once first)
scripts/build.sh --serve            # both languages and the language selector, http://localhost:8000/
```

## Build the site

```bash
scripts/build.sh
python3 scripts/check_links.py site/en site/fr   # broken local links, anchors and images
```

The static site is written to `site/`: `site/en/`, `site/fr/`, a root `index.html` choosing the language from the
browser, and redirections from the URLs of the former Sphinx documentation. On every push to `main`,
`.github/workflows/build-and-deploy.yml` builds it and deploys it to GitHub Pages.

## Writing pages

- Add a page to **both** `docs/en/` and `docs/fr/`, with the same path, and add it to `NAV` in `scripts/nav.py` (with
  its English and French titles), then run `python3 scripts/nav.py`. Do not edit `zensical*.toml` by hand.
- Images are stored once, in `docs/en/images/`. In an English page, reference them as usual (`../images/x.png`). In a
  French page, write the same path and run `python3 scripts/fr_paths.py`, which rewrites it to `../../en/images/x.png`
  (idempotent).
- Anchors are generated from the headings: French anchors differ from English ones.

## Configuration files and example decks

After a change in exaDEM, refresh the copies included in the pages with:

```bash
scripts/sync_files.sh /path/to/exaDEM
```

The PDF of the former documentation (exaDEM 1.2.2) is kept in `docs/en/_static/`, and also served at its former URL
`_static/exadem-1-2-2.pdf`.
