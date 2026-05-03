# Módulo de autenticación para la aplicación Streamlit con OIDC nativo
# Bibliotecas obligatorias: streamlit, Authlib
# Bibliotecas opcionales: httpx (se usa para conectar la app con servicios externos como APIs o Microsoft Graph.)
# Configuración necesaria: .streamlit/secrets.toml (con los parámetros de autenticación OIDC)

import streamlit as st

def mostrar_login():
    col_left, col_center, col_right = st.columns([1, 1.5, 1])  # Espaciado para centrar el contenido
    with col_center:
        st.markdown(f"<h1 style='color: #ff4713; text-align: center;'>🔐 Aplicación</h1>", unsafe_allow_html=True)
        st.divider()
        st.write("")
        st.button("Iniciar sesión", on_click=st.login, type="primary", use_container_width=True)