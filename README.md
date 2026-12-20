# Analyse de motifs dans les structures secondaires d'ARN

Projet de fin d'études (PFE) : récupération de structures 3D d'ARN depuis la base **PDB**, conversion en structures secondaires (notation *dot-bracket* étendue) avec **DSSR**, filtrage des données, puis analyse statistique et visualisation de la présence de **motifs personnalisés** (ex. `(())`, `([)]`) dans ces structures, via des graphiques et une petite interface web.

## Contexte

- **Structure primaire** : la séquence linéaire de nucléotides (mot sur l'alphabet `A, C, G, U`).
- **Structure secondaire** : les liaisons entre nucléotides (repliement de la molécule).
- **Notation dot-bracket** : `.` = nucléotide non apparié, `(` `)` = paire de base, `[` `]`, `{` `}`, `<` `>` puis `a`/`A`, `b`/`B`… = paires supplémentaires (pseudo-nœuds). Le caractère `&` sépare plusieurs chaînes dans la notation étendue.
- **Motif** : sous-séquence spécifique d'une expression dot-bracket (une fois les `.` retirés).

## Pipeline

```
RCSB PDB (fichiers .cif)  ──►  DSSR (3D → 2D)  ──►  output.txt / database.txt
                                                         │
                                                    filter_data.py
                                                         ▼
                                              filtered_database.txt
                                                         │
                         ┌───────────────────────────────┼───────────────────────┐
                         ▼                               ▼                       ▼
                 arn_size_graphs.py               arn_heatmap.py            main.py (Flask)
              (histogrammes de tailles)       (nuage de points / heatmaps)  (interface web)
```

## Structure du dépôt

| Fichier | Rôle |
|---|---|
| `rna.py` | Télécharge les structures ARN depuis RCSB (format `.cif.gz`), les décompresse, lance DSSR et écrit les expressions dot-bracket dans `output.txt` |
| `database.txt` | Données brutes produites par `rna.py` (une ligne par structure/chaîne : `ID  all_chains  expression`) |
| `filter_data.py` | Filtre `database.txt` → `filtered_database.txt` (voir ci-dessous) |
| `filtered_database.txt` | Base filtrée utilisée par tous les scripts d'analyse |
| `arn_size_graphs.py` | Histogrammes des tailles d'ARN + export `expression_sizes.csv` |
| `expression_sizes.csv` | Nombre d'expressions par taille |
| `arn_heatmap.py` | Nuage de points et heatmaps (taille de l'ARN vs nombre d'occurrences d'un motif) |
| `main.py` | Application web Flask : saisie d'un motif → génération des 3 graphiques |
| `templates/index.html` | Page web (template Jinja) |
| `static/styles.css` | Styles de la page web |
| `animation_rna_structure.py` | Animation matplotlib illustrant le repliement d'une séquence (G-A-C-U-C) |
| `Compte_rendu_PFE.docx` | Rapport du projet |

> **Attention à l'arborescence** : Flask cherche `index.html` dans un dossier `templates/` et `styles.css` dans un dossier `static/`. Créez-les s'ils n'existent pas. De même, renommez `_gitignore` en `.gitignore` et `_gitattributes` en `.gitattributes`.

```
.
├── main.py
├── filtered_database.txt
├── templates/
│   └── index.html
└── static/
    └── styles.css
```

## Format des données

Ligne brute (`database.txt`) :
```
1ABC all_chains (((..[[[..)))..]]]&(((...)))
```
Ligne filtrée (`filtered_database.txt`) : les chaînes séparées par `&` sont concaténées.
```
1ABC all_chains (((..[[[..)))..]]](((...)))
```

Les scripts d'analyse retirent ensuite les points (`.`) et les 16 premiers caractères (`ID␣all_chains␣`, soit 4 + 1 + 10 + 1) pour ne garder que l'expression de parenthèses.

## Installation

Python 3.9+ recommandé.

```bash
pip install flask matplotlib numpy seaborn requests
```

Uniquement pour la récupération des données (`rna.py`) :

- [`jq`](https://jqlang.github.io/jq/) (ex. `sudo apt install jq`)
- [`x3dna-dssr`](http://web.x3dna.org/) (licence à demander), à placer dans `dssr/x3dna-dssr` (chemin défini par la variable `DSSR` dans `rna.py`)
- `gunzip` (présent par défaut sous Linux/macOS)

## Utilisation

### 1. (Optionnel) Reconstruire la base de données

Un `database.txt` et un `filtered_database.txt` sont déjà fournis. Pour les régénérer :

```bash
python rna.py                      # télécharge, décompresse, lance DSSR → output.txt
mv output.txt database.txt         # rna.py écrit dans output.txt
python filter_data.py              # database.txt → filtered_database.txt
```

Le téléchargement concerne plusieurs milliers de fichiers : prévoyez du temps et de l'espace disque. Les fichiers dans `pdb-files/` peuvent être supprimés ensuite.

### 2. Histogrammes des tailles d'ARN

```bash
python arn_size_graphs.py
```

Affiche deux graphiques (échelle normale puis échelle logarithmique en ordonnée) et génère `expression_sizes.csv`.

### 3. Nuage de points et heatmaps (script)

```bash
python arn_heatmap.py
```

Le motif analysé est défini dans le script :

```python
custom_motif = "()"   # à modifier
```

Quatre graphiques s'affichent successivement (fermez une fenêtre pour passer à la suivante) :
1. nuage de points (taille de l'ARN en abscisse, nombre d'occurrences du motif en ordonnée) ;
2. heatmap 2D ;
3. `hist2d` avec échelle de couleur logarithmique ;
4. `hist2d` avec axes en log10 **et** couleur logarithmique (le plus lisible).

### 4. Interface web

```bash
python main.py
```

Ouvrez ensuite http://127.0.0.1:5000, saisissez un motif (ex. `(())`) et cliquez sur **Generate Plots**. Trois graphiques sont générés :

1. nuage de points ;
2. heatmap (couleur en échelle log) ;
3. heatmap en log10 sur les deux axes.

Si aucun ARN de la base ne contient le motif, le message « There is no motif in this database. » s'affiche.

> `main.py` lit `filtered_database.txt` dans le répertoire courant : lancez-le depuis la racine du projet.

### 5. Animation du repliement

```bash
python animation_rna_structure.py
```

## Remarques

- **Recherche de motifs** : deux fonctions existent dans `main.py` / `arn_heatmap.py` : `vintage_count_custom_motif` (texte littéral, utilisée actuellement) et `future_count_custom_motif` (expressions régulières). Les occurrences qui se chevauchent sont comptées (lookahead `(?=...)`).
- **Appariements** : `find_matching_parentheses` renvoie les couples de positions (1-indexés) des paires, par exemple `(([)])` → `(1,6);(2,4);(3,5)`. Cette représentation est plus générale que la simple notation par parenthèses.
- **Compatibilité NumPy** : `animation_rna_structure.py` utilise `np.math.comb`, supprimé dans NumPy 2.0. Remplacez par `from math import comb` puis `comb(n, i)`.
- **Données manquantes** : certains fichiers `.cif.gz` téléchargés sont en réalité des erreurs et ne se décompressent pas ; ils sont ignorés lors du traitement DSSR.

## Références

- RCSB PDB : https://www.rcsb.org/
- API de recherche RCSB : https://search.rcsb.org/index.html
- RNApdbee : http://rnapdbee.cs.put.poznan.pl/
- DSSR (3DNA) : http://web.x3dna.org/
- jq : https://jqlang.github.io/jq/
