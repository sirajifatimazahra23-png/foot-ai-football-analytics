# Foot AI : Intelligent Football Analytics

Mini-projet de Machine Learning réalisé dans le cadre du Bachelor Ingénierie informatique et IA (module Machine Learning et Intelligence Artificielle, décembre 2026).
 Prédiction dela note d'un joueur de football et analyser les profils de joueurs, avec une application web.

 **Application en ligne :** https://foot-ai-football-analytics-siraji.streamlit.app/

## Ce que fait le projet

- **Prédiction de performance** : régression linéaire et Random Forest pour prédire la note globale d'un joueur à partir de ses statistiques.
- **Analyse des joueurs** : clustering K-Means en 4 profils, radar chart pour comparer deux joueurs, recherche de joueurs similaires.
- **Application web** : une application Streamlit avec 4 onglets (prédire la note, profil d'un joueur, comparer deux joueurs, joueurs similaires).
-- **Cloud** : application conteneurisée avec Docker, pipeline GitHub Actions (tests et construction de l'image à chaque push) et déploiement sur Streamlit Community Cloud.

## Données

Jeu de données FIFA 22 (fichier Career Mode player datasets FIFA 15-22, feuille FIFA 22). Après nettoyage, 17 041 joueurs de champ sont utilisés. Le fichier Excel d'origine est trop lourd et n'est pas inclus dans le dépôt.

## Résultats

| Modèle | RMSE | R² |
|---|---|---|
| Régression linéaire | 3,30 | 0,76 |
| Random Forest | 1,29 | 0,96 |

Le Random Forest donne les meilleurs résultats. Le K-Means retrouve des profils proches des vrais postes : 81 % des défenseurs centraux sont dans le même groupe.

## Structure du projet

- `foot_ai.ipynb` : notebook (préparation, modèles, clustering, joueurs similaires)
- `app/app.py` : application Streamlit
- `app/Dockerfile` : image Docker de l'application
- `app/requirements.txt` : bibliothèques de l'application
- `app/*.joblib` et `app/joueurs.csv` : modèles et données utilisés par l'application
- `.github/workflows/ci.yml` : pipeline GitHub Actions
- `app/test_modeles.py` : tests automatiques des modèles et des données

## Lancer l'application

En local :

```
pip install -r app/requirements.txt
cd app
python -m streamlit run app.py
```

Avec Docker :

```
cd app
docker build -t foot-ai .
docker run -p 8501:8501 foot-ai
```

Puis ouvrir http://localhost:8501.

## Auteur

Fatima-zahra Siraji