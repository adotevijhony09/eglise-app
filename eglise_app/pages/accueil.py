import streamlit as st

st.title("🏠 Accueil")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-header">➕ <span>Ajouter membre(s)</span></div>', unsafe_allow_html=True)
    #st.write("Créer de nouveaux membres et consulter la liste.")
    if st.button("Ouvrir", key="btn_add_members"):
        st.switch_page("pages/ajouter_membre.py")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-header">🛠 <span>Ajouter au(x) service(s)</span></div>', unsafe_allow_html=True)
    #st.write("Attribuer un ou plusieurs services (LVE, Intercession, Protocole).")
    if st.button("Ouvrir ", key="btn_services"):
        st.switch_page("pages/services.py")
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-header">🔍 <span>Recherche</span></div>', unsafe_allow_html=True)
    #st.write("Trouver un membre et voir les services où il exerce.")
    if st.button("Ouvrir  ", key="btn_search"):
        st.switch_page("pages/recherche.py")
    st.markdown('</div>', unsafe_allow_html=True)
