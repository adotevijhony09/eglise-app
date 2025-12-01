import streamlit as st
import pandas as pd
from utils.queries import search_membres
from utils.helpers import dataframe_to_pdf

st.header("🔎 Recherche de membres")

# Initialiser l'état
if "search_triggered" not in st.session_state:
    st.session_state["search_triggered"] = False

with st.form("search_form"):
    # Champ unique de recherche
    q = st.text_input(
        "Critère de recherche (nom, prénom, email, téléphone…)",
        key="search_query"
    )

    colA, colB = st.columns([1, 1])
    with colA:
        do_search = st.form_submit_button("Rechercher", type="primary")
    with colB:
        do_clean = st.form_submit_button("Clean")

if do_search:
    st.session_state["search_triggered"] = True

if do_clean:
    # On vide tout l'état pour éviter l'erreur Streamlit
    st.session_state.clear()
    st.rerun()

if st.session_state.get("search_triggered", False):
    query = st.session_state.get("search_query", "").strip()
    rows = search_membres(query)  # ta fonction dans utils/queries.py
    df = pd.DataFrame(rows, columns=["ID", "Nom", "Prénom", "Sexe", "Téléphone", "Email"])

    if df.empty:
        st.info("Aucun résultat pour ces critères.")
    else:
        st.subheader("📋 Résultats")
        st.dataframe(df, use_container_width=True)

        pdf_buffer = dataframe_to_pdf(df, title="Résultats de la recherche", filename="recherche.pdf")
        st.download_button(
            "📄 Exporter PDF des résultats",
            data=pdf_buffer,
            file_name="recherche.pdf",
            mime="application/pdf"
        )
else:
    st.info("Entrez un critère puis cliquez sur Rechercher. Utilisez le bouton Clean pour réinitialiser la page.")
