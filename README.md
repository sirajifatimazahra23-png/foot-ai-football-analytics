# Foot AI : Intelligent Football Analytics

Mini-projet de Machine Learning réalisé dans le cadre du Bachelor Ingénierie informatique et IA (module Machine Learning et Intelligence Artificielle, décembre 2026).

> **Statut : en cours.** La préparation des données est terminée. La modélisation et l'analyse sont en cours de développement.

Le projet exploite des données de joueurs de football pour **prédire leur note globale** à partir de leurs statistiques, puis pour **regrouper les joueurs en profils** et les comparer visuellement.

## Objectifs

1. Prédire la note globale d'un joueur à partir de ses statistiques (âge, vitesse, tir, passes, dribble, défense, physique).
2. Regrouper les joueurs qui ont des profils proches et comparer des joueurs entre eux.

## Données

- Source : **Career Mode player datasets - FIFA 15-22** (Kaggle). Le projet utilise les données de la saison FIFA 22 : 19 239 joueurs et plus de 100 attributs.
- Après sélection des colonnes utiles et suppression des valeurs manquantes (principalement les gardiens de but), **17 041 joueurs** sont exploitables.
- Le fichier de données (environ 85 Mo) n'est pas inclus dans ce dépôt. Pour reproduire le projet : le télécharger sur Kaggle et le placer dans le même dossier que le notebook.

## Méthodologie

1. Chargement, exploration et nettoyage des données
2. Visualisation des distributions et des corrélations
3. Séparation entraînement (80 %) et test (20 %)
4. Entraînement et comparaison de modèles de régression : régression linéaire et Random Forest, évalués avec le RMSE et le R²
5. Analyse de l'importance des variables
6. Clustering K-Means des joueurs et interprétation des profils
7. Comparaison de joueurs avec des graphiques radar

## Avancement

- [x] Chargement et nettoyage des données
- [ ] Exploration : distributions et corrélations
- [ ] Modèles de prédiction (régression linéaire, Random Forest) et évaluation
- [ ] Importance des variables
- [ ] Clustering K-Means et interprétation des profils
- [ ] Graphiques radar de comparaison de joueurs
- [ ] Rapport du projet

## Résultats

À venir (le tableau sera complété après l'entraînement des modèles).

| Modèle | RMSE | R² |
| --- | --- | --- |
| Régression linéaire | [valeur] | [valeur] |
| Random Forest | [valeur] | [valeur] |

- Variables les plus influentes sur la note : [à compléter]
- Nombre de profils (clusters) obtenus : [k] ; interprétation : [à compléter]

## Technologies

Python, pandas, NumPy, scikit-learn, matplotlib, seaborn, Jupyter Notebook (VS Code).

## Installation et exécution

```bash
git clone https://github.com/sirajifatimazahra23-png/foot-ai-football-analytics.git
cd foot-ai-football-analytics
pip install -r requirements.txt
jupyter notebook foot_ai.ipynb
```

Les résultats sont reproductibles grâce à une graine aléatoire fixée (`random_state`).

## Structure du dépôt

```
foot-ai-football-analytics/
├── README.md
├── requirements.txt
├── .gitignore
└── foot_ai.ipynb      # notebook Jupyter commenté
```

Le fichier de données (Excel) est à placer à côté du notebook ; il est ignoré par Git.

## Perspectives

- Utiliser des données de plusieurs saisons pour suivre l'évolution des joueurs.
- Intégrer des statistiques réelles de matchs.
- Ajouter un tableau de bord Streamlit.

## Auteure

Fatima-Zahra Siraji, Bachelor Ingénierie informatique et IA.
