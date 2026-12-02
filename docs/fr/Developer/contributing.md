---
icon: material/source-pull
---

# Contribuer

Toute contribution à `exaDEM` est la bienvenue. En suivant ces recommandations, vous respectez le temps des
développeurs qui font vivre ce projet open source ; en retour, ils s'engagent à traiter avec la même attention vos
issues, vos correctifs et vos propositions de fonctionnalités.

## Gestionnaire d'issues

Le [gestionnaire d'issues](https://github.com/Collab4exaNBody/exaDEM/issues) est le canal privilégié pour les
signalements de bugs, les demandes de fonctionnalités et les pull requests. Merci de ne pas l'utiliser pour des demandes
d'aide personnelle : ouvrez plutôt une « discussion », afin que d'autres puissent profiter des réponses (ou contactez
directement les auteurs pour une demande très particulière).

## Signaler un bug

Un bug est un dysfonctionnement avéré et reproductible du code du dépôt. Un signalement de bug bien rédigé est
extrêmement précieux.

- Utilisez la recherche des issues GitHub : vérifiez que le problème n'a pas déjà été signalé.
- Vérifiez que le problème n'a pas déjà été corrigé : essayez de le reproduire avec la dernière branche `main`.
- Isolez le problème : idéalement, créez un cas test réduit.
- Étiquetez l'issue avec le label « bug ».

Un bon signalement contient toutes les informations utiles, sans qu'il soit nécessaire de vous relancer :
environnement, étapes pour reproduire le problème, compilateurs et système d'exploitation, résultat attendu.

## Pull requests

Les pull requests de qualité — correctifs, améliorations, nouvelles fonctionnalités — sont d'une aide précieuse.
Elles doivent rester ciblées et ne pas contenir de commits sans rapport avec leur objet.

Avant de vous lancer dans une pull request d'envergure (nouvelle fonctionnalité, refactorisation, ...), prenez
contact avec les développeurs : vous éviterez de consacrer beaucoup de temps à un travail qu'ils ne souhaiteraient pas
intégrer. Respectez
les conventions de code du projet (indentation, commentaires, ...) et ses autres exigences (comme la couverture de
tests).

Les demandes de fonctionnalités sont bienvenues ; vérifiez toutefois que votre idée entre dans le périmètre et les
objectifs du projet, et donnez autant de détails et de contexte que possible.

## Style

Le code est formaté avec clang-format, en style Google limité à 120 colonnes. Passez clang-format avant d'envoyer une
pull request. Sous VS Code, ajoutez ceci à votre `settings.json` :

```json linenums="1"
{
    "clang-format.style": "{BasedOnStyle: Google, ColumnLimit: 120}",
    "C_Cpp.errorSquiggles": "disabled",
    "files.associations": {
        "*.cu": "cpp",
        "*.hpp": "cpp"
    },
    "[cpp]": {
        "editor.defaultFormatter": "xaver.clang-format",
        "editor.formatOnSave": true
    }
}
```

Les membres des structures suivent la convention `name_`. Les messages de commit s'écrivent en anglais, à
l'impératif, comme le recommande le guide de contribution de Git : « make xyzzy do frotz » plutôt que
« [This patch] makes xyzzy do frotz » ou « [I] changed xyzzy to do frotz », comme si vous donniez un ordre au code.

## Tests

Vérifiez que les tests passent, en lançant depuis le répertoire de compilation :

```bash
ctest --test-dir example
```

Si vous ajoutez une fonctionnalité, ajoutez les tests de non-régression correspondants.

## Processus de revue

Compte tenu de la taille du code, un seul relecteur est désigné. Si la revue tarde au-delà d'une ou deux semaines,
mentionnez `rprat-pro` ou `carrardt` dans la conversation.

!!! important

    En soumettant un correctif, vous acceptez que les propriétaires du projet distribuent votre travail selon les
    termes de la licence Apache 2.0.
