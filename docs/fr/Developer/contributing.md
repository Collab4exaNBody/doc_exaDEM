---
icon: material/source-pull
---

# Contribuer

Les contributions à `exaDEM` sont très appréciées. Suivre ces recommandations montre que vous respectez le temps des
développeurs qui gèrent ce projet open source. En retour, ils devraient faire preuve du même respect en traitant votre
issue ou en évaluant vos correctifs et fonctionnalités.

## Gestionnaire d'issues

Le [gestionnaire d'issues](https://github.com/Collab4exaNBody/exaDEM/issues) est le canal privilégié pour les
signalements de bugs, les demandes de fonctionnalités et les pull requests. Merci de ne pas l'utiliser pour des demandes
d'assistance personnelle : ouvrez une « discussion » pour que d'autres puissent profiter des réponses (ou contactez
directement les auteurs pour des demandes très spécifiques).

## Signaler un bug

Un bug est un problème démontrable causé par le code du dépôt. Les bons signalements de bugs sont extrêmement utiles.

- Utilisez la recherche des issues GitHub : vérifiez que le problème n'a pas déjà été signalé.
- Vérifiez que le problème n'a pas déjà été corrigé : essayez de le reproduire avec la dernière branche `main`.
- Isolez le problème : idéalement, créez un cas test réduit.
- Étiquetez l'issue avec le label « bug ».

Un bon signalement ne devrait pas obliger les autres à vous relancer pour obtenir des informations : environnement,
étapes pour reproduire, compilateurs et système d'exploitation, résultat attendu.

## Pull requests

Les bonnes pull requests — correctifs, améliorations, nouvelles fonctionnalités — sont d'une aide précieuse. Elles
doivent rester ciblées et éviter les commits sans rapport.

Demandez avant de vous lancer dans une pull request importante (nouvelles fonctionnalités, refactorisation, ...), sinon
vous risquez de passer beaucoup de temps sur quelque chose que les développeurs ne souhaiteront pas intégrer. Respectez
les conventions de code du projet (indentation, commentaires, ...) et ses autres exigences (comme la couverture de
tests).

Les demandes de fonctionnalités sont les bienvenues, mais prenez le temps de vérifier que votre idée correspond au
périmètre et aux objectifs du projet, et donnez autant de détails et de contexte que possible.

## Style

Le code est formaté avec clang-format, style Google avec une limite de 120 colonnes. Lancez clang-format avant
d'envoyer une pull request. Avec VS Code, ajoutez à votre `settings.json` :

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

Les membres des structures suivent la convention `name_`. Les messages de commit sont à l'impératif, en anglais, comme
le décrit le guide de contribution de Git : « make xyzzy do frotz » plutôt que « [This patch] makes xyzzy do frotz » ou
« [I] changed xyzzy to do frotz », comme si vous donniez des ordres au code.

## Tests

Vérifiez que les tests passent, depuis le répertoire de compilation :

```bash
ctest --test-dir example
```

Si vous ajoutez une fonctionnalité, ajoutez les tests de non-régression correspondants.

## Processus de revue

Vu la taille du code, un seul relecteur est désigné. Si la revue prend plus d'une ou deux semaines, mentionnez
`rprat-pro` ou `carrardt` dans la conversation.

!!! important

    En soumettant un correctif, vous acceptez que les propriétaires du projet distribuent votre travail selon les
    termes de la licence Apache 2.0.
