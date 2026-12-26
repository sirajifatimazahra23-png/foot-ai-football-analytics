import os

import joblib
import pandas as pd

DOSSIER = os.path.dirname(os.path.abspath(__file__))
STATS = ["pace", "shooting", "passing", "dribbling", "defending", "physic"]


def test_donnees():
    df = pd.read_csv(os.path.join(DOSSIER, "joueurs.csv"))
    assert len(df) > 10000
    assert "profil" in df.columns


def test_prediction_note():
    modele = joblib.load(os.path.join(DOSSIER, "modele_rf.joblib"))
    x = pd.DataFrame([[25, 80, 80, 80, 80, 40, 70]], columns=["age"] + STATS)
    note = modele.predict(x)[0]
    assert 40 <= note <= 99


def test_profil_joueur():
    scaler = joblib.load(os.path.join(DOSSIER, "scaler.joblib"))
    kmeans = joblib.load(os.path.join(DOSSIER, "kmeans.joblib"))
    x = pd.DataFrame([[80, 80, 80, 80, 40, 70]], columns=STATS)
    assert kmeans.predict(scaler.transform(x))[0] in [0, 1, 2, 3]
    