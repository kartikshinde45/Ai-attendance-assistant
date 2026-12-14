
import streamlit as st
import segno
import io


@st.dialog("Share Class Link")
def share_subject_dialog(subject_name, subject_code):

    app_domain = "Ai-attendance-assistant.streamlit.app"
    join_url = f"{app_domain}?join-code={subject_code}"

    st.markdown("""
        <style>
        div[data-testid="stDialog"] > div {
            background-color: #000000 !important;
        }

        div[data-testid="stDialog"] h1,
        div[data-testid="stDialog"] h2,
        div[data-testid="stDialog"] h3,
        div[data-testid="stDialog"] p,
        div[data-testid="stDialog"] span,
        div[data-testid="stDialog"] label {
            color: #FFFFFF !important;
        }

        div[data-testid="stDialog"] code {
            color: #FFFFFF !important;
            background-color: #262626 !important;
        }

        div[data-testid="stDialog"] pre {
            background-color: #262626 !important;
        }

        div[data-testid="stDialog"] [data-testid="stAlert"] {
            background-color: #262626 !important;
            color: #FFFFFF !important;
        }

        div[data-testid="stDialog"] [data-testid="stAlert"] p {
            color: #FFFFFF !important;
        }
        </style>
    """, unsafe_allow_html=True)

    st.subheader(subject_name)

    st.write("Share this subject code with your students.")

    qr = segno.make(join_url)

    out = io.BytesIO()
    qr.save(out, kind='png', scale=10, border=2)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Copy Link")
        st.code(join_url)
        st.code(subject_code)
        st.info("Copy this link to share on WhatsApp or Email")

    with col2:
        st.markdown("### Scan to Join")
        st.image(
            out.getvalue(),
            caption="QR Code for class joining",
            width=200
        )
