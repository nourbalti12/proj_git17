# Boîte à outils de gestion commerciale

## Description

Ce projet est une boîte à outils développée en Python pour effectuer
différents calculs de gestion commerciale.

Il permet de calculer la marge, la TVA, les intérêts simples
et le total des ventes.

Ce projet est réalisé dans le cadre du module
Outils collaboratifs Git/GitHub.

## Objectifs

- Calculer la marge commerciale.
- Calculer la TVA et le prix TTC.
- Calculer les intérêts simples.
- Calculer le total des ventes.
- Utiliser Git pour suivre les modifications.
- Publier le projet sur GitHub.
- Utiliser les branches et résoudre un conflit.

## Technologies utilisées

- Python 3
- Git
- GitHub
- Visual Studio Code

## Organisation des fichiers

- `.gitignore` : fichiers ignorés par Git.
- `README.md` : documentation du projet.
- `marge.py` : calcul de la marge.
- `parametres.py` : configuration du taux de TVA.
- `tva.py` : calcul de la TVA et du prix TTC.
- `interets.py` : calcul des intérêts simples.
- `ventes.py` : calcul du total des ventes.
- `test_calculs.py` : tests automatiques.

## Exécution

Ouvrir un terminal dans le dossier du projet.

Calcul de la marge :

```bash
python marge.py
```

Calcul de la TVA :

```bash
python tva.py
```

Calcul des intérêts :

```bash
python interets.py
```

Calcul du total des ventes :

```bash
python ventes.py
```

## Tests

Pour vérifier les calculs :

```bash
python -m unittest -v
```

## Gestion du projet avec Git

Le projet utilise Git pour enregistrer les modifications
et GitHub pour héberger le dépôt.

Commandes principales :

```bash
git status
git add .
git commit -m "Description de la modification"
git push
```

## Auteur

Nom et prénom : À compléter

Filière : Licence Business Data Analysis

Niveau : Première année

Module : Outils collaboratifs Git/GitHub