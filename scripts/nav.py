#!/usr/bin/env python3
"""Writes zensical.toml (English) and zensical.fr.toml (French) from a single navigation tree.
usage: scripts/nav.py   (run from the repository root)"""

# (English title, French title, page or list of children)
NAV = [
    ("Home", "Accueil", "index.md"),
    ("Overview", "Présentation", [
        (None, None, "Overview/overview.md"),
        ("Features", "Fonctionnalités", "Overview/features.md"),
        ("Code evolution", "Évolution du code", "Overview/releases.md"),
    ]),
    ("Build & Install", "Compilation & installation", [
        (None, None, "BuildInstall/index.md"),
        (None, None, "BuildInstall/cmake_installation.md"),
        (None, None, "BuildInstall/spack_installation.md"),
        (None, None, "BuildInstall/optional_packages.md"),
        (None, None, "BuildInstall/running.md"),
    ]),
    ("Beginner Guide", "Guide débutant", [
        (None, None, "Beginner/index.md"),
        ("Getting Started", "Premiers pas", [
            (None, None, "Beginner/GettingStarted/index.md"),
            (None, None, "Beginner/GettingStarted/building_blocks.md"),
            (None, None, "Beginner/GettingStarted/configuration_files.md"),
            (None, None, "Beginner/GettingStarted/yaml_basics.md"),
        ]),
        ("Simulation Starter Pack", "Kit de démarrage", [
            (None, None, "Beginner/StarterPack/index.md"),
            (None, None, "Beginner/StarterPack/1_global.md"),
            (None, None, "Beginner/StarterPack/2_domain.md"),
            (None, None, "Beginner/StarterPack/3_particles.md"),
            (None, None, "Beginner/StarterPack/4_drivers.md"),
            (None, None, "Beginner/StarterPack/5_force_field.md"),
            (None, None, "Beginner/StarterPack/6_output.md"),
            (None, None, "Beginner/StarterPack/7_example.md"),
        ]),
    ]),
    ("User Guide", "Guide utilisateur", [
        (None, None, "User/index.md"),
        ("Simulation Graph", "Graphe de simulation", "User/SimulationGraph/index.md"),
        ("Numerical Scheme", "Schéma numérique", "User/NumericalScheme/index.md"),
        ("Particles", "Particules", [
            (None, None, "User/Particles/index.md"),
            (None, None, "User/Particles/spheres.md"),
            (None, None, "User/Particles/polyhedra.md"),
            (None, None, "User/Particles/fields.md"),
            (None, None, "User/Particles/frame.md"),
        ]),
        ("Force Field", "Champ de forces", [
            (None, None, "User/ForceField/index.md"),
            (None, None, "User/ForceField/contact_laws.md"),
            (None, None, "User/ForceField/contact_operators.md"),
            (None, None, "User/ForceField/multimat.md"),
            (None, None, "User/ForceField/hertz_verification.md"),
            (None, None, "User/ForceField/external_forces.md"),
            (None, None, "User/ForceField/brownian_motion.md"),
        ]),
        ("Fragmentation", "Fragmentation", "User/Fragmentation/index.md"),
        ("Barostat", "Barostat", "User/Barostat/index.md"),
        ("Drivers", "Drivers", [
            (None, None, "User/Drivers/index.md"),
            (None, None, "User/Drivers/cylinder.md"),
            (None, None, "User/Drivers/surface.md"),
            (None, None, "User/Drivers/ball.md"),
            (None, None, "User/Drivers/rshape.md"),
            (None, None, "User/Drivers/modify_motion.md"),
            (None, None, "User/Drivers/io.md"),
            (None, None, "User/Drivers/extractor.md"),
            (None, None, "User/Drivers/advanced.md"),
        ]),
        ("Input / Output", "Entrées / sorties", [
            (None, None, "User/IO/index.md"),
            (None, None, "User/IO/checkpoint_restart.md"),
            (None, None, "User/IO/dump_tools.md"),
            (None, None, "User/IO/rockable.md"),
            (None, None, "User/IO/xyz.md"),
            (None, None, "User/IO/shapes.md"),
        ]),
        ("Post-processing", "Post-traitement", [
            (None, None, "User/PostProcessing/index.md"),
            (None, None, "User/PostProcessing/paraview.md"),
            (None, None, "User/PostProcessing/contact_network.md"),
            (None, None, "User/PostProcessing/cell_projection.md"),
            (None, None, "User/PostProcessing/interactions.md"),
            (None, None, "User/PostProcessing/stress_tensor.md"),
            (None, None, "User/PostProcessing/counters.md"),
        ]),
        ("External Packages", "Paquets externes", "User/External/index.md"),
        ("Python Toolkit", "Outils Python", "User/Python/index.md"),
    ]),
    ("Tutorials", "Tutoriels", [
        (None, None, "Tutorials/index.md"),
        (None, None, "Tutorials/spheres_examples.md"),
        (None, None, "Tutorials/polyhedra_examples.md"),
        (None, None, "Tutorials/showcases.md"),
        (None, None, "Tutorials/hexapod_drum.md"),
        (None, None, "Tutorials/blade.md"),
        (None, None, "Tutorials/public_examples.md"),
    ]),
    ("Performance", "Performances", "Performance/index.md"),
    ("Developer Guide", "Guide développeur", [
        (None, None, "Developer/index.md"),
        (None, None, "Developer/parallelization.md"),
        (None, None, "Developer/classifier.md"),
        (None, None, "Developer/mutator_field.md"),
        (None, None, "Developer/contributing.md"),
    ]),
    ("References", "Références", "References/index.md"),
    ("About", "À propos", "About/index.md"),
]

LANGS = {
    "en": dict(file="zensical.toml", idx=0, description="exaDEM: a Discrete Element Method code built on exaNBody and onika"),
    "fr": dict(file="zensical.fr.toml", idx=1, description="exaDEM : un code de méthode des éléments discrets construit sur exaNBody et onika"),
}


def nav_toml(items, idx, indent=4):
    pad = " " * indent
    out = []
    for item in items:
        title, page = item[idx], item[2]
        if isinstance(page, list):
            out.append('%s{"%s" = [\n%s\n%s]}' % (pad, title, ",\n".join(nav_toml(page, idx, indent + 4)), pad))
        elif title is None:
            out.append('%s"%s"' % (pad, page))
        else:
            out.append('%s{"%s" = "%s"}' % (pad, title, page))
    return out


TEMPLATE = open("scripts/zensical.template.toml").read()
for lang, cfg in LANGS.items():
    text = TEMPLATE.replace("@LANG@", lang).replace("@DESCRIPTION@", cfg["description"])
    text = text.replace("@NAV@", ",\n".join(nav_toml(NAV, cfg["idx"])))
    open(cfg["file"], "w").write("# Generated by scripts/nav.py from scripts/zensical.template.toml: do not edit.\n" + text)
    print("wrote", cfg["file"])
