import pandas as pd
import streamlit as st
import plotly.express as px
import pathlib as Path

BASE_DIR = Path(__file__).resolve().parent.parent

st.set_page_config(layout="wide")
st.title("Clustering d'actions : risque / rendement")

noms_clusters = {
    "0": "Low-Vol / Core",
    "1": "Risque / Sous-performance",
    "2": "Croissance dynamique",
}
ordre_clusters = [noms_clusters["0"], noms_clusters["1"], noms_clusters["2"]]

df = pd.read_csv(BASE_DIR / "data" / "resultats_clusters.csv")
df["cluster"] = df["cluster"].astype(str).map(noms_clusters)  
colonnes = ["rendement annualisé", "volatilité annualisé", "max drawdown", "ratio sharpe"]
cols_numeriques = ["PC1", "PC2"] + colonnes

# Arrondi à 3 chiffres après la virgule sur les colonnes numériques
df[cols_numeriques] = df[cols_numeriques].round(3)


choix = st.sidebar.multiselect(f"Actions ({len(df)} disponibles)", sorted(df["ticker"]))
if choix:
    df_filtre = df[df["ticker"].isin(choix)]
else:
    df_filtre = df
    
# cluster colors
couleurs_clusters = {
    noms_clusters["0"]: "#2ECC71",  # Vert émeraude
    noms_clusters["1"]: "#E74C3C",  # Rouge corail
    noms_clusters["2"]: "#3498DB",  # Bleu vif
}
# Graphique PCA interactif
st.subheader("PCA")
fig = px.scatter(
    df_filtre, x="PC1", y="PC2", color="cluster",
    color_discrete_map=couleurs_clusters,
    hover_name="ticker", hover_data=colonnes,
    text="ticker" if choix else None, 
    category_orders={"cluster": ["0", "1", "2"]},
    height=600,
)
fig.update_traces(marker_size=9, textposition="top center")
# Mêmes axes avec ou sans filtre, pour garder la position de chaque action
fig.update_xaxes(range=[df["PC1"].min() - 0.5, df["PC1"].max() + 0.5])
fig.update_yaxes(range=[df["PC2"].min() - 0.5, df["PC2"].max() + 0.5])
st.plotly_chart(fig)

st.subheader("Actions affichées")
st.dataframe(df_filtre[["ticker", "cluster"] + colonnes].round(3), hide_index=True)

st.subheader("Profil moyen par cluster (toutes les actions)")
st.dataframe(df.groupby("cluster")[colonnes].mean().round(3))
