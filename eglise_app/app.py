import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Gestion des membres", page_icon="📖", layout="wide")

# Logo + Nom
col1, col2 = st.columns([1, 4])
with col1:
    st.image("assets/icons/cerf.jpg", width=120)
with col2:
    st.markdown(
        "<h1 style='margin-bottom:0;'>Convention Évangélique pour le Réveil de la Fin</h1>",
        unsafe_allow_html=True
    )
    st.markdown(
        "<h2 style='color:#2c3e50;'>📖 Gestion des membres de l'église</h2>",
        unsafe_allow_html=True
    )

#st.write("Utilise le menu de gauche pour naviguer entre les pages.")
st.info("Conseil: commence par Ajouter membre(s), puis attribue des services, et utilise la Recherche.")
