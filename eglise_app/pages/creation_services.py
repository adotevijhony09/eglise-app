import streamlit as st
import pandas as pd
from utils.queries import (
    list_membres, list_roles, add_role, delete_role,
    assign_roles, membres_par_role, list_serviteurs
)
from utils.helpers import dataframe_to_pdf

st.set_page_config(page_title="Gestion des services", layout="wide")
st.title("⛪ Gestion des services de l'église")

# --- Partie 1 : Création et suppression de services ---
st.header("➕ Création et gestion des services")

with st.form("add_service_form"):
    nom_role = st.text_input("Nom du service (ex: INTERCESSION)")
    submit = st.form_submit_button("Ajouter")
if submit:
    if not nom_role.strip():
        st.error("Le nom du service est obligatoire.")
    else:
        add_role(nom_role.strip())
        st.success(f"✅ Service '{nom_role}' ajouté avec succès.")

roles = list_roles()
if roles:
    df_roles = pd.DataFrame(roles, columns=["ID", "Nom du service"])
    st.dataframe(df_roles, use_container_width=True)

    # Suppression d'un service
    role_to_delete = st.selectbox("Choisir un service à supprimer", [r[1] for r in roles])
    if st.button("🗑️ Supprimer ce service"):
        rid = [r[0] for r in roles if r[1] == role_to_delete][0]
        delete_role(rid)
        st.success(f"✅ Service '{role_to_delete}' supprimé avec succès.")
else:
    st.info("Aucun service enregistré pour le moment.")

st.divider()

# --- Partie 2 : Attribuer des services ---
st.header("🛠 Attribuer des services")

membres = list_membres()
if not membres or not roles:
    st.warning("⚠️ Ajoute d'abord des membres et des services.")
else:
    df_membres = pd.DataFrame(membres, columns=["ID","Nom","Prénom","Sexe","Téléphone","Email"])
    search = st.text_input("🔎 Rechercher un membre")
    if search:
        mask = df_membres.apply(lambda row: row.astype(str).str.contains(search, case=False).any(), axis=1)
        df_membres = df_membres[mask]
    st.dataframe(df_membres, use_container_width=True)

    membre_id = st.selectbox("Choisir un membre par ID", df_membres["ID"].tolist())
    role_labels = st.multiselect("Choisir un ou plusieurs services", [r[1] for r in roles])

    if st.button("Attribuer"):
        if not role_labels:
            st.error("Choisis au moins un service.")
        else:
            assign_roles(membre_id, [r[0] for r in roles if r[1] in role_labels])
            st.success(f"✅ Membre {membre_id} attribué au(x) service(s) : {', '.join(role_labels)}")

st.divider()
