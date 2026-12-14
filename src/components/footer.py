import streamlit as st

def footer_home():
    st.markdown("""
        <div style="display: flex; justify-content: center; align-items: center; gap: 6px; margin-top: 2rem;">
            <p style="font-weight: bold; color: white; margin: 0;">
                Created with ❤️ by
            </p>
            <p style="font-weight: bold; color: #FFD700; margin: 0;">
                Alpha
            </p>
        </div>
    """, unsafe_allow_html=True)

def footer_dashboard():
    st.markdown("""
        <div style="display: flex; justify-content: center; align-items: center; gap: 6px; margin-top: 2rem;">
            <p style="font-weight: bold; color: black; margin: 0;">
                Created with ❤️ by
            </p>
            <p style="font-weight: bold; color: #FFD700; margin: 0;">
                Alpha
            </p>
        </div>
    """, unsafe_allow_html=True)