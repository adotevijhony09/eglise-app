import streamlit as st
import pandas as pd
from utils.queries import add_membre, list_membres, update_membre, delete_membre
from utils.helpers import validate_email, validate_phone, required, error_box, dataframe_to_pdf

st.header("➕ Ajouter membre(s)")

# --- Formulaire d'ajout ---
with st.form("add_form", clear_on_submit=True):
    colA, colB = st.columns(2)
    with colA:
        nom = st.text_input("Nom")
        prenom = st.text_input("Prénom")
        sexe = st.selectbox("Sexe", ["Homme", "Femme"])
    with colB:
        telephone = st.text_input("Téléphone")
        email = st.text_input("Email")

    submitted = st.form_submit_button("Enregistrer")
    if submitted:
        # Si email/téléphone peuvent être vides, ne valider que s'ils sont renseignés
        if not required(nom):
            error_box(st, "Le nom est obligatoire.")
        elif not required(prenom):
            error_box(st, "Le prénom est obligatoire.")
        elif email and not validate_email(email):
            error_box(st, "Format d'email invalide.")
        elif telephone and not validate_phone(telephone):
            error_box(st, "Format de téléphone invalide.")
        else:
            add_membre(nom.strip(), prenom.strip(), sexe, telephone.strip(), email.strip())
            st.success("✅ Membre ajouté avec succès.")
            st.rerun()

# --- Liste des membres ---
st.subheader("📋 Liste des membres")
rows = list_membres()
df = pd.DataFrame(rows, columns=["ID","Nom","Prénom","Sexe","Téléphone","Email"])
st.dataframe(df, use_container_width=True)

# Bouton Export PDF (aligné sous le tableau)
pdf_buffer = dataframe_to_pdf(df, title="Liste des membres", filename="membres.pdf")
st.download_button(
    label="📄 Exporter PDF",
    data=pdf_buffer,
    file_name="membres.pdf",
    mime="application/pdf",
    help="Télécharger la liste des membres en PDF"
)

st.divider()

# --- Sélection du membre à modifier / supprimer ---
st.subheader("✏️ Modifier ou supprimer un membre")

if len(rows) == 0:
    st.info("Aucun membre à afficher pour modification ou suppression.")
else:
    membres_options = {f"{row[1]} {row[2]} (ID:{row[0]})": row for row in rows}
    selected_label = st.selectbox("Choisir un membre", list(membres_options.keys()))

    if selected_label:
        membre = membres_options[selected_label]

        # Champs pré-remplis
        col1, col2 = st.columns(2)
        with col1:
            nom_edit = st.text_input("Nom", membre[1], key=f"nom_edit_{membre[0]}")
            prenom_edit = st.text_input("Prénom", membre[2], key=f"prenom_edit_{membre[0]}")
            sexe_edit = st.selectbox(
                "Sexe", ["Homme", "Femme"],
                index=0 if membre[3] == "Homme" else 1,
                key=f"sexe_edit_{membre[0]}"
            )
        with col2:
            tel_edit = st.text_input("Téléphone", membre[4] or "", key=f"tel_edit_{membre[0]}")
            email_edit = st.text_input("Email", membre[5] or "", key=f"email_edit_{membre[0]}")

        # Boutons alignés: Modifier et Supprimer
        bcol1, bcol2 = st.columns([1, 1])
        with bcol1:
            do_update = st.button("Mettre à jour", key=f"update_{membre[0]}")
        with bcol2:
            do_delete = st.button("🗑️ Supprimer", key=f"delete_{membre[0]}")

        # Action: Mettre à jour
        if do_update:
            if not required(nom_edit):
                error_box(st, "Le nom est obligatoire.")
            elif not required(prenom_edit):
                error_box(st, "Le prénom est obligatoire.")
            elif email_edit and not validate_email(email_edit):
                error_box(st, "Format d'email invalide.")
            elif tel_edit and not validate_phone(tel_edit):
                error_box(st, "Format de téléphone invalide.")
            else:
                update_membre(
                    membre_id=membre[0],
                    nom=nom_edit.strip(),
                    prenom=prenom_edit.strip(),
                    sexe=sexe_edit,
                    telephone=tel_edit.strip(),
                    email=email_edit.strip()
                )
                st.success("✅ Informations mises à jour avec succès.")
                st.rerun()

        # Confirmation de suppression sans modal
        # On utilise st.session_state pour afficher un bloc de confirmation uniquement après clic sur "Supprimer"
        confirm_key = f"confirm_delete_{membre[0]}"
        if do_delete:
            st.session_state[confirm_key] = True

        if st.session_state.get(confirm_key, False):
            st.warning(f"Vous allez supprimer {membre[1]} {membre[2]} (ID:{membre[0]}) et tous ses services associés.")
            c1, c2 = st.columns([1, 1])
            with c1:
                confirm = st.button("Oui, supprimer définitivement", type="primary", key=f"confirm_{membre[0]}")
            with c2:
                cancel = st.button("Annuler", key=f"cancel_{membre[0]}")

            if confirm:
                # delete_membre doit aussi supprimer les services liés (membre_roles)
                delete_membre(membre[0])
                st.success(f"🗑️ Membre {membre[1]} {membre[2]} supprimé, ainsi que ses services.")
                st.session_state[confirm_key] = False
                st.rerun()
            elif cancel:
                st.session_state[confirm_key] = False
                st.info("Suppression annulée.")
