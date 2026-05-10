<div align="center">

# Freight Network

Analyse exploratoire d'un réseau synthétique de fret aérien avec Python et NetworkX.

![Python](https://img.shields.io/badge/Python-Data%20Science-3776AB?logo=python&logoColor=white)
![NetworkX](https://img.shields.io/badge/NetworkX-Graph%20Analysis-234B6D)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Frames-150458?logo=pandas&logoColor=white)
![Graph Analytics](https://img.shields.io/badge/Graph%20Analytics-Centrality%20%26%20Resilience-093C5D)
![Pytest](https://img.shields.io/badge/Pytest-Tested-0A9EDC?logo=pytest&logoColor=white)
![Status](https://img.shields.io/badge/Status-Exploratory-6A8FA8)
[![CI](https://github.com/VicoD3X/freight-network/actions/workflows/ci.yml/badge.svg)](https://github.com/VicoD3X/freight-network/actions/workflows/ci.yml)

</div>

## Présentation

Ce projet modélise un réseau fictif de fret aérien sous forme de graphe orienté pondéré. Les aéroports sont représentés comme des nœuds, les routes cargo comme des arêtes, et les volumes de fret comme poids.

L'objectif est simple : transformer un problème logistique en objet graphe, calculer des métriques interprétables, puis produire une synthèse exploitable sans utiliser de données sensibles.

## Résultat Rapide

Le dataset synthétique contient :

- 21 aéroports ;
- 35 routes cargo ;
- 1 composante connexe principale ;
- un top hub par volume pondéré : `SIN` ;
- une analyse de résilience par retrait du hub `SIN`.

Le retrait de `SIN` conserve une seule composante connexe, mais réduit le réseau de 21 à 20 nœuds et de 35 à 29 routes. Dans ce jeu synthétique, `SIN` concentre un volume important sans fragmenter totalement le réseau.

![Vue du réseau synthétique](reports/freight_network_overview.png)

## Résultats Visuels

Les graphes ci-dessous sont générés depuis `data/freight_routes.csv` avec :

```bash
python scripts/build_graph_report.py
```

### Vue globale du réseau

Cette vue représente le réseau cargo synthétique sous forme de graphe orienté pondéré. Les aéroports sont les nœuds, les routes sont les arêtes, et l'épaisseur des routes augmente avec le volume `cargo_tons`.

![Vue du réseau synthétique](reports/freight_network_overview.png)

### Communautés du réseau

Cette visualisation projette le réseau en non orienté pour identifier des groupes d'aéroports plus fortement reliés entre eux. Elle aide à lire la structure régionale du réseau fictif.

![Communautés du réseau](reports/freight_network_communities.png)

### Hubs par volume cargo

Ce graphique classe les aéroports selon leur degré pondéré par volume cargo. Il met en avant les hubs qui concentrent le plus de flux dans ce jeu synthétique.

![Top hubs par volume cargo](reports/top_hubs_by_cargo.png)

### Routes les plus chargées

Ce graphique isole les routes cargo les plus importantes en volume. Il permet d'identifier rapidement les corridors structurants du réseau.

![Routes les plus chargées](reports/top_routes_by_cargo.png)

### Centralités comparées

Cette vue compare deux rôles différents : les nœuds avec une forte centralité d'intermédiarité, qui servent de ponts, et les nœuds avec un PageRank pondéré élevé, qui reçoivent ou redistribuent beaucoup de flux.

![Comparaison des centralités](reports/centrality_comparison.png)

### Résilience par retrait de hub

Cette analyse retire le hub le plus chargé et compare la connectivité avant/après. L'objectif n'est pas de simuler une situation réelle, mais de montrer comment un graphe permet de tester simplement une hypothèse de vulnérabilité.

![Impact du retrait d'un hub](reports/hub_resilience_impact.png)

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
- PageRank pondéré sans dépendance SciPy ;
- routes les plus chargées ;
- taille des composantes avant et après retrait d'un hub.

## Structure

```text
.
|-- data/                  # Dataset synthétique
|-- reports/               # Rapports générés et visualisation
|-- scripts/               # Script de génération du rapport
|-- src/freight_network/   # Code Python réutilisable
|-- tests/                 # Tests unitaires légers
|-- requirements.txt
|-- requirements-dev.txt
`-- README.md
```

## Installation

```bash
python -m venv .venv
pip install -r requirements.txt -r requirements-dev.txt
```

Sur Windows, si `python` n'est pas disponible :

```powershell
py -m venv .venv
& ./.venv/Scripts/python.exe -m pip install -r requirements.txt -r requirements-dev.txt
```

## Commandes

Générer le rapport :

```bash
python scripts/build_graph_report.py
```

Lancer les tests :

```bash
pytest -q
```

Lancer le lint :

```bash
ruff check src scripts tests
```

## Rapports

Les sorties versionnées permettent de lire le résultat sans exécuter le projet :

- [`reports/freight_network_report.md`](reports/freight_network_report.md)
- [`reports/freight_network_report.json`](reports/freight_network_report.json)
- [`reports/freight_network_overview.png`](reports/freight_network_overview.png)
- [`reports/freight_network_communities.png`](reports/freight_network_communities.png)
- [`reports/top_hubs_by_cargo.png`](reports/top_hubs_by_cargo.png)
- [`reports/top_routes_by_cargo.png`](reports/top_routes_by_cargo.png)
- [`reports/centrality_comparison.png`](reports/centrality_comparison.png)
- [`reports/hub_resilience_impact.png`](reports/hub_resilience_impact.png)

## Limites

- Données synthétiques.
- Pas de données temps réel.
- Pas de tracking opérationnel.
- Pas de données sensibles.
- Pas de modélisation de capacité avion.
- Pas d'optimisation de routes.
- Analyse exploratoire uniquement.

## Positionnement

Ce projet est une première base pratique sur NetworkX. Il montre comment construire un graphe depuis des données tabulaires, calculer des métriques pertinentes, interpréter les résultats et documenter les limites.

Il complète des projets plus orientés qualité de données, SQL, Spark, NLP et séries temporelles en ajoutant une brique graph analytics simple et testable.
