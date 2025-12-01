import streamlit as st
import pandas as pd
from utils.queries import membres_par_role, list_roles, list_serviteurs
from utils.helpers import dataframe_to_pdf

st.set_page_config(page_title="Services", layout="wide")
st.title("📊 Services et serviteurs")

# --- Partie 1 : Vues d’ensemble par service ---
st.header("📋 Vues d’ensemble par service")

roles = list_roles()
if roles:
    # On parcourt les services par paquets de 2
    for i in range(0, len(roles), 2):
        cols = st.columns(2)  # toujours 2 colonnes par ligne
        for j in range(2):
            if i + j < len(roles):
                rid, rname = roles[i + j]
                rows = membres_par_role(rid)
                count = len(rows)
                with cols[j]:
                    st.container(border=True)
                    st.metric(label=rname, value=f"{count} membres", delta="👥")
                    if st.button(f"Voir {rname}", key=f"btn_{rname}"):
                        df_service = pd.DataFrame(rows, columns=["ID","Nom","Prénom","Téléphone","Email"])
                        st.markdown(f"### 👥 Membres du service {rname}")
                        st.dataframe(df_service, use_container_width=True)
                        pdf_buffer = dataframe_to_pdf(df_service, title=f"Membres du service {rname}", filename=f"{rname}.pdf")
                        st.download_button("📄 Exporter PDF", data=pdf_buffer, file_name=f"{rname}.pdf", mime="application/pdf")
else:
    st.info("Aucun service enregistré pour le moment.")


st.divider()

# --- Partie 2 : Vue globale des serviteurs ---
st.header("🌍 Vue globale des serviteurs")

serviteurs = list_serviteurs()
if serviteurs:
    df_serviteurs = pd.DataFrame(serviteurs, columns=["ID","Nom","Prénom","Sexe","Téléphone","Email","Services"])
    st.dataframe(df_serviteurs, use_container_width=True)

    pdf_buffer = dataframe_to_pdf(df_serviteurs, title="Vue globale des serviteurs", filename="serviteurs.pdf")
    st.download_button("📄 Exporter PDF global", data=pdf_buffer, file_name="serviteurs.pdf", mime="application/pdf")
else:
    st.info("Aucun serviteur enregistré (aucun membre n'a encore de service).")
