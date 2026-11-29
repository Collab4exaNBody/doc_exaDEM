#!/bin/bash
# Copies the exaDEM default configuration files and the example decks included in the documentation pages.
# Usage: scripts/sync_files.sh <exaDEM source tree>
set -e
SRC=${1:?usage: $0 <exaDEM source tree>}
DOCS=$(cd "$(dirname "$0")/.." && pwd)/docs/files
mkdir -p "${DOCS}"
cp "${SRC}"/data/config/main-config.msp "${SRC}"/data/config/config_globals.msp \
   "${SRC}"/data/config/config_spheres.msp "${SRC}"/data/config/config_polyhedra.msp \
   "${SRC}"/data/config/config_numerical_schemes.msp "${SRC}"/data/config/config_barostat.msp \
   "${SRC}"/data/config/config_paraview.msp "${SRC}"/data/config/config_cell_projection.msp "${DOCS}/"
cp "${SRC}"/example/spheres/rotating-drum/rotating-drum-common.msp \
   "${SRC}"/example/spheres/rotating-drum/rotating-drum-periodic.msp \
   "${SRC}"/example/spheres/rigid-surface/rigid_surface.msp "${DOCS}/"
echo "copied $(ls "${DOCS}" | wc -l) files to ${DOCS}"
