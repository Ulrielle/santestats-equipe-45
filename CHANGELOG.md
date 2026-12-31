# Journal des modifications

Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/) ;
numéros de version selon le [versionnage sémantique](https://semver.org/lang/fr/).

## [Non publié]

## [0.2.0] - 2026-12-31

### Ajouté

- Conversion des glycémies exprimées en g/L vers le mg/dL (issue 1).
- Ajout d'une catégorie pour les IMC supérieurs ou égaux à 40, nommée « Obésité massive » (issue 3).
- Répartition par service (nombre de patients et IMC moyen) à la fin du rapport.
- Ajout de trois règles d'équipe dans CONTRIBUTING.md.

### Modifié

- Centralisation du seuil d'hyperglycémie et ajout de deux tests unitaires.
- L'obésité est détaillée en trois classes dans le rapport : modérée, sévère et massive.

## [0.1.0] - 2026-11-02

### Ajouté

- Calcul et classification de l'IMC.
- Conversion des glycémies mg/dL et mmol/L vers mg/dL.
- Chargement de la cohorte synthétique et rapport en ligne de commande.


