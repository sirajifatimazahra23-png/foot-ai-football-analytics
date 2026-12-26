import os
from math import pi

import joblib
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from sklearn.neighbors import NearestNeighbors

DOSSIER = os.path.dirname(os.path.abspath(__file__))
STATS = ["pace", "shooting", "passing", "dribbling", "defending", "physic"]
COLS_MODELE = ["age"] + STATS
PROFILS = {
    0: "Défenseurs",
    1: "Milieux et défenseurs polyvalents",
    2: "Joueurs offensifs de niveau moyen",
    3: "Joueurs offensifs de haut niveau",
}

st.set_page_config(page_title="Foot AI", page_icon="⚽", layout="wide")


@st.cache_data
def charger_donnees():
    return pd.read_csv(os.path.join(DOSSIER, "joueurs.csv"))


@st.cache_resource
def charger_modeles():
    modele = joblib.load(os.path.join(DOSSIER, "modele_rf.joblib"))
    scaler = joblib.load(os.path.join(DOSSIER, "scaler.joblib"))
    kmeans = joblib.load(os.path.join(DOSSIER, "kmeans.joblib"))
    return modele, scaler, kmeans


df = charger_donnees()
modele, scaler, kmeans = charger_modeles()


@st.cache_resource
def preparer_voisins():
    X = scaler.transform(df[STATS])
    nn = NearestNeighbors(n_neighbors=6).fit(X)
    return X, nn


# Liste des joueurs, les meilleurs en premier
noms = df.sort_values("overall", ascending=False)["short_name"].drop_duplicates().tolist()
import unicodedata


def normaliser(texte):
    # enlever les accents et passer en minuscules
    texte = unicodedata.normalize("NFD", str(texte))
    return "".join(c for c in texte if unicodedata.category(c) != "Mn").lower()


def choisir_joueur(label, key, defaut=0):
    recherche = st.text_input(
        f"🔍 Rechercher : {label}", key=key + "_txt", placeholder="Tape un nom, ex : Messi"
    )
    if recherche:
        liste = [n for n in noms if normaliser(recherche) in normaliser(n)]
        index = 0
    else:
        liste = noms
        index = defaut
    if not liste:
        st.warning("Aucun joueur trouvé.")
        return None
    return st.selectbox(label, liste, index=index, key=key)


def radar(joueurs):
    angles = [n / len(STATS) * 2 * pi for n in range(len(STATS))]
    angles += angles[:1]
    fig, ax = plt.subplots(figsize=(5, 5), subplot_kw={"polar": True})
    for nom in joueurs:
        j = df[df["short_name"] == nom].iloc[0]
        valeurs = [j[s] for s in STATS]
        valeurs += valeurs[:1]
        ax.plot(angles, valeurs, label=nom)
        ax.fill(angles, valeurs, alpha=0.1)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(STATS)
    ax.set_ylim(0, 100)
    ax.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1))
    return fig


st.title("⚽ Foot AI – Intelligent Football Analytics")
st.caption("Prédiction de la note d'un joueur et analyse des profils (données FIFA 22)")

tab1, tab2, tab3, tab4 = st.tabs(
    ["Prédire la note", "Profil d'un joueur", "Comparer deux joueurs", "Joueurs similaires"]
)

# --- Onglet 1 : prédiction ---
with tab1:
    st.subheader("Prédire la note d'un joueur")
    c1, c2 = st.columns(2)
    with c1:
        age = st.slider("Âge", 16, 40, 25)
        pace = st.slider("Vitesse (pace)", 20, 99, 70)
        shooting = st.slider("Tir (shooting)", 15, 99, 55)
    with c2:
        passing = st.slider("Passes (passing)", 20, 99, 60)
        dribbling = st.slider("Dribble (dribbling)", 20, 99, 65)
        defending = st.slider("Défense (defending)", 10, 99, 50)
        physic = st.slider("Physique (physic)", 25, 99, 65)

    valeurs = pd.DataFrame(
        [[age, pace, shooting, passing, dribbling, defending, physic]],
        columns=COLS_MODELE,
    )
    note = modele.predict(valeurs)[0]
    cluster = kmeans.predict(scaler.transform(valeurs[STATS]))[0]
    st.metric("Note prédite", f"{note:.1f}")
    st.write("Profil du joueur :", PROFILS[cluster])

# --- Onglet 2 : profil d'un joueur ---
with tab2:
    st.subheader("Profil d'un joueur")
    nom = st.selectbox("Choisis un joueur", noms, key="profil")
    j = df[df["short_name"] == nom].iloc[0]
    st.write(
        f"**{j['short_name']}** | poste : {j['player_positions']} | "
        f"âge : {j['age']} | note : {j['overall']}"
    )
    st.write("Profil :", j["profil"])
    st.bar_chart(j[STATS].astype(float))

# --- Onglet 3 : radar ---
with tab3:
    st.subheader("Comparer deux joueurs")
    a = st.selectbox("Joueur 1", noms, index=0, key="r1")
    b = st.selectbox("Joueur 2", noms, index=1, key="r2")
    st.pyplot(radar([a, b]))

# --- Onglet 4 : joueurs similaires ---
with tab4:
    st.subheader("Joueurs similaires")
    nom = st.selectbox("Choisis un joueur", noms, key="sim")
    i = df.index[df["short_name"] == nom][0]
    X, nn = preparer_voisins()
    _, idx = nn.kneighbors(X[i].reshape(1, -1))
    st.dataframe(
        df.iloc[idx[0][1:]][["short_name", "player_positions", "overall", "age"]]
    )