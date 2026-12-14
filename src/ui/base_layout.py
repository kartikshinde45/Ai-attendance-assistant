
import streamlit as st


# ------------------------------------------------------------
# CLASSICAL PALETTE
# ------------------------------------------------------------

# Parchment  #F5F0E6
# Ivory      #FBF8F1
# Navy       #1F2A44
# Burgundy   #6B1E2E
# Antique    #A8883A
# Black      #000000


# ------------------------------------------------------------
# HOME SCREEN BACKGROUND
# ------------------------------------------------------------

def style_background_home():

    st.markdown("""
        <style>

            .stApp {
                background: #F5F0E6 !important;
            }

            /* Student Card */
            .stApp div[data-testid="stColumn"]:nth-child(1) {
                background-color: #FBF8F1 !important;
                padding: 2.5rem !important;
                border-radius: 4px !important;
                border: 1px solid #C9BFA6 !important;
                border-top: 4px solid #1F2A44 !important;
                box-shadow: 0 2px 0 #E4DCC8,
                            0 8px 18px rgba(43, 38, 32, 0.08);
            }

            /* Teacher Card */
            .stApp div[data-testid="stColumn"]:nth-child(2) {
                background-color: #FBF8F1 !important;
                padding: 2.5rem !important;
                border-radius: 4px !important;
                border: 1px solid #C9BFA6 !important;
                border-top: 4px solid #6B1E2E !important;
                box-shadow: 0 2px 0 #E4DCC8,
                            0 8px 18px rgba(43, 38, 32, 0.08);
            }

            /* Mobile Home Cards */
            @media (max-width: 768px) {

                .stApp div[data-testid="stColumn"]:nth-child(1),
                .stApp div[data-testid="stColumn"]:nth-child(2) {
                    padding: 1.2rem !important;
                }

            }

        </style>
    """, unsafe_allow_html=True)


# ------------------------------------------------------------
# DASHBOARD BACKGROUND
# ------------------------------------------------------------

def style_background_dashboard():

    st.markdown("""
        <style>

            .stApp {
                background: #F5F0E6 !important;
            }

        </style>
    """, unsafe_allow_html=True)


# ------------------------------------------------------------
# BASE LAYOUT
# ------------------------------------------------------------

def style_base_layout():

    st.markdown("""
        <style>

            @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;500;600;700&display=swap');

            @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&display=swap');

            @import url('https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&display=swap');


            /* Hide Streamlit Top Bar */

            #MainMenu,
            footer,
            header {
                visibility: hidden;
            }


            /* Main Container */

            .block-container {
                width: 100% !important;
                max-width: 1200px !important;
                padding-top: 1.5rem !important;
                padding-left: 2rem !important;
                padding-right: 2rem !important;
                padding-bottom: 2rem !important;
            }


            /* Headings */

            h1 {
                font-family: 'Playfair Display', Georgia, serif !important;
                font-size: clamp(1.8rem, 5vw, 3.5rem) !important;
                line-height: 1.15 !important;
                margin-bottom: 0rem !important;
                color: #000000 !important;
                overflow-wrap: anywhere;
            }

            h2 {
                font-family: 'Playfair Display', Georgia, serif !important;
                font-size: clamp(1.4rem, 3.5vw, 2rem) !important;
                line-height: 1.2 !important;
                margin-bottom: 0rem !important;
                color: #000000 !important;
                overflow-wrap: anywhere;
            }

            h3, h4 {
                font-family: 'Cormorant Garamond', Georgia, serif !important;
                color: #000000 !important;
                overflow-wrap: anywhere;
            }


            /* Body Text */

            p, li, label, .stMarkdown {
                font-family: 'EB Garamond', Georgia, serif !important;
                font-size: 1.15rem;
                line-height: 1.6;
                color: #000000 !important;
            }


            /* Images */

            img {
                max-width: 100%;
                height: auto;
                object-fit: contain;
            }


            /* Buttons */

            button[kind="primary"] {
                font-family: 'EB Garamond', Georgia, serif !important;
                font-size: 1.1rem !important;
                letter-spacing: 0.03em !important;
                border-radius: 3px !important;
                background-color: #1F2A44 !important;
                color: #FBF8F1 !important;
                padding: 10px 24px !important;
                border: 1px solid #A8883A !important;
                transition: background-color 0.25s ease-in-out !important;
            }

            button[kind="secondary"] {
                font-family: 'EB Garamond', Georgia, serif !important;
                font-size: 1.1rem !important;
                letter-spacing: 0.03em !important;
                border-radius: 3px !important;
                background-color: #6B1E2E !important;
                color: #FBF8F1 !important;
                padding: 10px 24px !important;
                border: 1px solid #A8883A !important;
                transition: background-color 0.25s ease-in-out !important;
            }

            button[kind="tertiary"] {
                font-family: 'EB Garamond', Georgia, serif !important;
                font-size: 1.1rem !important;
                letter-spacing: 0.03em !important;
                border-radius: 3px !important;
                background-color: transparent !important;
                color: #1F2A44 !important;
                padding: 10px 24px !important;
                border: 1px solid #1F2A44 !important;
            }


            /* Button Hover */

            button[kind="primary"]:hover {
                background-color: #2E3C61 !important;
            }

            button[kind="secondary"]:hover {
                background-color: #86283C !important;
            }

            button[kind="tertiary"]:hover {
                background-color: #EDE6D3 !important;
            }


            /* Button Text */

            button[kind="primary"] *,
            button[kind="secondary"] * {
                color: #FBF8F1 !important;
            }

            button[kind="tertiary"] * {
                color: #1F2A44 !important;
            }


            /* ==========================================
               NOTIFICATIONS
            ========================================== */

            /* SUCCESS */

            div[data-testid="stAlert"]:has(svg[data-testid="stIconSuccess"]),
            div[data-testid="stAlert"]:has([data-testid="stIconSuccess"]) {
                background: #205C2C !important;
                border: 2px solid #A8883A !important;
                border-radius: 6px !important;
            }


            /* ERROR */

            div[data-testid="stAlert"]:has(svg[data-testid="stIconError"]),
            div[data-testid="stAlert"]:has([data-testid="stIconError"]) {
                background: #6B1E2E !important;
                border: 2px solid #A8883A !important;
                border-radius: 6px !important;
            }


            /* WARNING */

            div[data-testid="stAlert"]:has(svg[data-testid="stIconWarning"]),
            div[data-testid="stAlert"]:has([data-testid="stIconWarning"]) {
                background: #765515 !important;
                border: 2px solid #A8883A !important;
                border-radius: 6px !important;
            }


            /* INFO */

            div[data-testid="stAlert"]:has(svg[data-testid="stIconInfo"]),
            div[data-testid="stAlert"]:has([data-testid="stIconInfo"]) {
                background: #1F2A44 !important;
                border: 2px solid #A8883A !important;
                border-radius: 6px !important;
            }


            /* Notification Text */

            div[data-testid="stAlert"] p,
            div[data-testid="stAlert"] span,
            div[data-testid="stAlert"] div,
            div[data-testid="stAlert"] label,
            div[data-testid="stAlert"] li,
            div[data-testid="stAlert"] strong,
            div[role="alert"] p,
            div[role="alert"] span {

                color: #FFFFFF !important;
                font-family: 'EB Garamond', Georgia, serif !important;
                font-weight: 600 !important;

            }


            /* Notification Icons */

            div[data-testid="stAlert"] svg,
            div[data-testid="stAlert"] svg path {

                color: #FFFFFF !important;
                fill: #FFFFFF !important;
                stroke: #FFFFFF !important;

            }


            /* Toast */

            div[data-testid="stToast"] {

                background: #1F2A44 !important;
                border: 2px solid #A8883A !important;
                border-radius: 6px !important;

            }

            div[data-testid="stToast"] * {
                color: #FFFFFF !important;
            }


            /* ==========================================
               TABLE RESPONSIVENESS
            ========================================== */

            [data-testid="stDataFrame"] {
                max-width: 100%;
            }


            /* ==========================================
               MOBILE RESPONSIVENESS
            ========================================== */

            @media screen and (max-width: 768px) {

                .block-container {
                    padding-top: 1rem !important;
                    padding-left: 0.8rem !important;
                    padding-right: 0.8rem !important;
                    padding-bottom: 1.5rem !important;
                }

                h1 {
                    font-size: 1.8rem !important;
                }

                h2 {
                    font-size: 1.45rem !important;
                }

                h3 {
                    font-size: 1.2rem !important;
                }

                p, li, label, .stMarkdown {
                    font-size: 1rem;
                    line-height: 1.5;
                }

                /* Stack columns vertically on mobile */

                div[data-testid="stHorizontalBlock"] {
                    flex-wrap: wrap !important;
                    gap: 0.8rem !important;
                }

                div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
                    min-width: 100% !important;
                    flex: 1 1 100% !important;
                }

                /* Mobile buttons */

                .stButton button,
                button[kind="primary"],
                button[kind="secondary"],
                button[kind="tertiary"] {

                    width: 100% !important;
                    min-height: 42px !important;
                    padding: 8px 12px !important;
                    font-size: 1rem !important;

                }

                /* Images */

                [data-testid="stImage"] img {
                    max-width: 100% !important;
                    height: auto !important;
                }

                /* Dialogs */

                div[role="dialog"] {
                    width: 95% !important;
                    max-width: 95% !important;
                }

            }


            /* SMALL MOBILE */

            @media screen and (max-width: 400px) {

                .block-container {
                    padding-left: 0.6rem !important;
                    padding-right: 0.6rem !important;
                }

                h1 {
                    font-size: 1.55rem !important;
                }

                h2 {
                    font-size: 1.3rem !important;
                }

            }

        </style>
    """, unsafe_allow_html=True)


# ------------------------------------------------------------
# DISPLAY LOGO
# ------------------------------------------------------------

def display_logo():
    st.image("assets/logo.png", width=180)


# ------------------------------------------------------------
# DISPLAY TEACHER IMAGE
# ------------------------------------------------------------

def display_teacher_image():
    st.image("assets/teacher.png", use_container_width=True)


# ------------------------------------------------------------
# DISPLAY STUDENT IMAGE
# ------------------------------------------------------------

def display_student_image():
    st.image("assets/student.png", use_container_width=True)
