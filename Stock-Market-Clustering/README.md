# 📊 Stock Market Risk & Return Clustering

**Analyse quantitative et segmentation des actions du S&P 500 par Machine Learning**

## 1. Présentation du projet

Ce projet consiste à analyser et segmenter les actions du **S&P 500** selon leurs caractéristiques de risque et de rendement, en utilisant des techniques de Machine Learning non supervisé.

L'objectif est d'identifier des groupes d'actions présentant des profils financiers similaires afin de faciliter leur comparaison et d'améliorer la compréhension de leurs comportements sur les marchés financiers.

Le projet combine l'analyse quantitative des marchés financiers, le clustering avec K-Means, la réduction de dimensionnalité par PCA et une application interactive développée avec Streamlit.

## 2. Objectifs

- Collecter et préparer les données historiques des actions du S&P 500.
- Calculer les principaux indicateurs de performance et de risque financier.
- Identifier des groupes homogènes d'actions à l'aide de K-Means.
- Évaluer la qualité du clustering avec le Silhouette Score et l'inertie.
- Réduire la dimensionnalité des données avec l'Analyse en Composantes Principales (PCA).
- Visualiser et explorer les résultats à travers un dashboard interactif.

## 3. Méthodologie

Le projet est organisé en plusieurs étapes :

### Étape 1 – Collecte des données

- Source : Yahoo Finance.
- Bibliothèques : `yfinance` et `PyTickerSymbols`.
- Univers initial : 309 actions.
- Historique : 2 années de données quotidiennes.
- Variable principale : prix de clôture ajusté (*Adjusted Close* via `auto_adjust=True`).

### Étape 2 – Nettoyage et préparation

Les opérations effectuées comprennent :

- Suppression de certaines actions selon les critères retenus dans le projet.
- Suppression des colonnes entièrement manquantes.
- Conservation des actions présentant au moins 95 % de données disponibles.
- Traitement des valeurs manquantes avec Forward Fill.
- Vérification de l'ordre chronologique et des valeurs de prix.

Le dataset final contient 300 actions.

### Étape 3 – Calcul des indicateurs financiers

Les rendements journaliers sont calculés à partir des prix de clôture.

Les indicateurs suivants sont utilisés :

| Indicateur | Description |
|---|---|
| Rendement annualisé | Rendement moyen journalier annualisé |
| Volatilité annualisée | Mesure du risque total |
| Maximum Drawdown | Perte maximale depuis un sommet historique |
| Skewness | Asymétrie de la distribution des rendements |
| Kurtosis | Aplatissement de la distribution |
| Ratio de Sharpe | Rendement annualisé rapporté à la volatilité |

### Étape 4 – Préparation des variables

Trois indicateurs sont retenus pour le clustering :

- Rendement annualisé.
- Volatilité annualisée.
- Maximum Drawdown.

Les valeurs extrêmes sont limitées par winsorisation aux quantiles 1 % et 99 %, puis les variables sont standardisées avec `StandardScaler`.

### Étape 5 – Clustering avec K-Means

L'algorithme K-Means est utilisé pour identifier les groupes d'actions présentant des caractéristiques financières similaires.

Le nombre de clusters est étudié pour plusieurs valeurs de K (de 2 à 8), à l'aide de :

- **Inertia** : mesure la dispersion des observations autour des centroïdes.
- **Silhouette Score** : évalue la cohésion et la séparation des clusters.

Le modèle final utilise **3 clusters**, avec `random_state=42` et `n_init=20`.

Les clusters sont ensuite renumérotés selon leur volatilité moyenne croissante.

### Étape 6 – Réduction de dimensionnalité avec PCA

L'Analyse en Composantes Principales (PCA) permet de projeter les données standardisées sur deux dimensions :

- PC1 : première composante principale.
- PC2 : deuxième composante principale.

Cette représentation facilite la visualisation des groupes et l'analyse de leur séparation.

### Étape 7 – Dashboard interactif

Une application développée avec Streamlit et Plotly permet de :

- Visualiser les clusters sur un graphique PCA interactif.
- Filtrer les actions par ticker.
- Comparer les indicateurs financiers des actions sélectionnées.
- Consulter les profils financiers moyens par cluster.

## 4. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage principal |
| Pandas & NumPy | Manipulation et traitement des données |
| yfinance | Collecte des données financières |
| Scikit-learn | K-Means, PCA, StandardScaler et Silhouette Score |
| Matplotlib & Seaborn | Visualisation exploratoire |
| Plotly | Graphiques interactifs |
| Streamlit | Développement du dashboard |
| Jupyter Notebook | Analyse et expérimentation |

## 5. Structure du projet

```text
Stock-Market-Clustering/
│
├── data/
│   ├── raw/
│   │   └── S&P_data.csv
│   │
│   └── processed/
│       └── clean_close_data.csv
│
├── notebooks/
│   └── clustering_simple.ipynb
│
├── app/
│   └── app.py
│
├── results/
│   └── resultats_clusters.csv
│
├── requirements.txt
│
├── README.md

## 6. Installation et exécution

### Prérequis

- Python 3.10 ou supérieur.
- Git.
- pip.

### Installation

Cloner le dépôt :

```bash
git clone https://github.com/USERNAME/Stock-Market-Clustering.git
```

Accéder au dossier :

```bash
cd Stock-Market-Clustering
```

Créer un environnement virtuel :

```bash
python -m venv venv
```

Activer l'environnement sous Windows :

```bash
venv\Scripts\activate
```

Installer les dépendances :

```bash
pip install -r requirements.txt
pip install plotly pytickersymbols
```

### Lancer le dashboard

```bash
streamlit run app.py
```

L'application sera accessible depuis le navigateur à l'adresse locale indiquée par Streamlit.

## 7. Résultats et visualisations

Le projet produit :

- Une segmentation de 300 actions en trois clusters.
- Une représentation PCA en deux dimensions.
- Une comparaison des indicateurs financiers.
- Un tableau récapitulatif des actions et de leur appartenance aux clusters.
- Un dashboard interactif permettant d'explorer les résultats.

Les trois groupes sont présentés dans le dashboard sous les appellations suivantes :

- **Low-Vol / Core**
- **Risque / Sous-performance**
- **Croissance dynamique**

Ces appellations constituent une interprétation des groupes qui doit être confrontée aux statistiques moyennes de chaque cluster.

## 8. Limites du projet

- L'analyse repose sur deux années de données historiques.
- Les résultats dépendent de la période d'observation et de la composition de l'univers étudié.
- K-Means suppose une structure de groupes relativement adaptée à une segmentation par distance.
- Les performances passées ne garantissent pas les performances futures.
- Le ratio de Sharpe calculé ici ne soustrait pas explicitement un taux sans risque.

## 9. Perspectives d'amélioration

Plusieurs extensions peuvent enrichir le projet :

- Comparer K-Means avec Hierarchical Clustering et DBSCAN.
- Étudier la stabilité des clusters sur différentes périodes.
- Intégrer des indicateurs financiers supplémentaires.
- Comparer les clusters à des indices de référence.
- Développer un module de sélection de portefeuille à partir des groupes identifiés.
- Ajouter une analyse de performance hors échantillon.

## 10. Conclusion

Ce projet met en application des méthodes de Data Science dans le domaine de la finance quantitative.

Il permet de combiner la collecte de données financières, le calcul d'indicateurs de risque et de performance, le Machine Learning non supervisé et la visualisation interactive.

**Domaines :** Financial Data Science | Quantitative Finance | Machine Learning | Risk Analysis | Portfolio Analytics

---

*Projet académique – Master Finance & Data Science.*
