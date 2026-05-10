# Freight Network

Analyse exploratoire d'un réseau synthétique de fret aérien avec Python et NetworkX.

## Objectif

Ce projet modélise un réseau de fret aérien sous forme de graphe orienté pondéré. Les aéroports sont représentés comme des nœuds, les routes cargo comme des arêtes, et les volumes de fret comme poids.

L'objectif est d'identifier :

- les hubs les plus importants ;
- les routes les plus structurantes ;
- les aéroports jouant un rôle de pont ;
- l'impact simple de la suppression d'un hub sur la connectivité du réseau.

## Données

Le fichier `data/freight_routes.csv` contient un petit réseau synthétique de routes cargo.

Colonnes principales :

- `origin`, `destination` : codes aéroport ;
- `origin_country`, `destination_country` : pays associés aux aéroports ;
- `region` : zone ou corridor de la route ;
- `flights_per_week` : fréquence synthétique ;
- `cargo_tons` : volume fictif utilisé comme poids ;
- `avg_delay_minutes` : délai moyen fictif ;
- `distance_km` : distance approximative.

Les données sont synthétiques et ne représentent pas des flux réels de fret aérien. Elles sont utilisées uniquement pour démontrer une démarche d'analyse de graphes.

## Stack

- Python
- pandas
- NetworkX
- matplotlib
- pytest

## Méthode

1. Chargement des routes cargo.
2. Construction d'un graphe orienté pondéré.
3. Calcul des centralités.
4. Identification des hubs.
5. Détection de communautés sur projection non orientée.
6. Analyse simple de résilience par retrait d'un hub.
7. Export d'un rapport JSON, Markdown et d'une visualisation statique.

## Métriques Calculées

- centralité de degré ;
- in-degree et out-degree ;
- degré pondéré par `cargo_tons` ;
- betweenness centrality ;
- PageRank pondéré ;
- routes les plus chargées ;
- taille des composantes avant et après retrait d'un hub.

## Commandes

Installer les dépendances :

```bash
pip install -r requirements.txt -r requirements-dev.txt
```

Générer le rapport :

```bash
python scripts/build_graph_report.py
```

Lancer les tests :

```bash
pytest
```

## Résultats Générés

La commande principale génère :

- `reports/freight_network_report.json`
- `reports/freight_network_report.md`
- `reports/freight_network_overview.png`

Ces fichiers sont régénérables et ne sont pas versionnés par défaut.

## Limites

- Données synthétiques.
- Pas de données temps réel.
- Pas de tracking opérationnel.
- Pas de modélisation de capacité avion.
- Pas d'optimisation de routes.
- Analyse exploratoire uniquement.

## Positionnement

Ce projet sert de première base pratique sur NetworkX. Il montre comment transformer un problème concret en graphe, calculer des métriques pertinentes, interpréter les résultats et documenter les limites sans utiliser de données sensibles.

