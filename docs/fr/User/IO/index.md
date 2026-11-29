---
icon: material/file-swap-outline
---

# Entrées / sorties

- [**Reprise**](checkpoint_restart.md) — fichiers MPI-IO `.dump`, l'opérateur `restart`, fichiers des drivers
- [**Outils de dump**](dump_tools.md) — inspection et conversion des fichiers `.dump`
- [**Format Rockable**](rockable.md) — lecture et écriture des fichiers Rockable `.conf`
- [**Format XYZ**](xyz.md) — lecture et écriture des fichiers `.xyz`
- [**Formes**](shapes.md) — lecture des formes polyédriques

## Arborescence des sorties

`io_config` définit l'arborescence des fichiers de sortie. Ses valeurs par défaut sont définies dans la configuration
par défaut ; vous pouvez les changer en redéfinissant le bloc `io_tree`.

| Paramètre | Description |
| :--- | :--- |
| `dir_name` | répertoire de sortie principal, `ExaDEMOutputDir` par défaut |
| `log_name` | fichier de log, `log.txt` par défaut |
| `avg_stress_tensor_name` | fichier du tenseur des contraintes moyen, `AvgStressTensor.txt` par défaut |
| `interaction_basename` | préfixe des fichiers d'interactions, `InteractionOutputDir-` par défaut |

```yaml linenums="1"
io_tree:
  - io_config:
     dir_name: "ExaDEMOutputDir"
     log_name: "log.txt"
     avg_stress_tensor_name: "AvgStressTensor.txt"
     interaction_basename: "InteractionOutputDir-"
```

Les principaux sous-répertoires de `dir_name` sont :

| Répertoire | Contenu |
| :--- | :--- |
| `CheckpointFiles/` | points de reprise (`exadem_%010d.dump`), drivers, formes |
| `ParaviewOutputFiles/` | fichiers ParaView |
| `ExaDEMAnalyses/` | sorties du batch `analyses` |
