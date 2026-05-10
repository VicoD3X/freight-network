# Freight Network - Rapport d'analyse

Ce rapport est généré depuis un dataset synthétique de routes de fret aérien.

## Synthèse graphe

- Aéroports : 21
- Routes : 35
- Composantes connexes : 1

## Top hubs par volume

| Aéroport | Volume pondéré | Betweenness | PageRank |
|---|---:|---:|---:|
| SIN | 3980 | 0.108 | 0.122 |
| DXB | 3140 | 0.061 | 0.025 |
| JFK | 3100 | 0.089 | 0.035 |
| PVG | 2920 | 0.068 | 0.054 |
| FRA | 2710 | 0.111 | 0.022 |

## Routes les plus chargées

| Origine | Destination | Cargo tons | Vols / semaine | Région |
|---|---|---:|---:|---|
| SIN | HKG | 1100 | 30 | Asia |
| FRA | DXB | 980 | 26 | Europe-Middle East |
| HKG | PVG | 900 | 21 | Asia |
| DXB | SIN | 860 | 22 | Middle East-Asia |
| PVG | ICN | 760 | 19 | Asia |

## Résilience simple

- Hub retiré : SIN
- Composantes avant / après : 1 / 1
- Taille du plus grand composant avant / après : 21 / 20

## Limites

- Données synthétiques.
- Pas de données temporelles réelles.
- Pas de modélisation de capacité avion.
- Pas d'optimisation de routes.
- Analyse exploratoire uniquement.
