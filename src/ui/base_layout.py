import streamlit as st

# ------------------------------------------------------------
# CLASSICAL PALETTE (everything except the headings)
#   Parchment  #F5F0E6   page background
#   Ivory      #FBF8F1   card surface
#   Navy       #1F2A44   primary button
#   Burgundy   #6B1E2E   secondary button
#   Antique    #A8883A   gold borders
#   Ink        #2B2620   body text
# ------------------------------------------------------------


# HOME SCREEN BACKGROUND
def style_background_home():

    st.markdown("""
        <style>

            /* Main Background - Parchment */
            .stApp {
                background: #F5F0E6 !important;
            }

            /* Student Card - Aged Ivory with Navy Rule */
            .stApp div[data-testid="stColumn"]:nth-child(1) {
                background-color: #FBF8F1 !important;
                padding: 2.5rem !important;
                border-radius: 4px !important;
                border: 1px solid #C9BFA6 !important;
                border-top: 4px solid #1F2A44 !important;
                box-shadow: 0 2px 0 #E4DCC8, 0 8px 18px rgba(43, 38, 32, 0.08);
            }

            /* Teacher Card - Aged Ivory with Burgundy Rule */
            .stApp div[data-testid="stColumn"]:nth-child(2) {
                background-color: #FBF8F1 !important;
                padding: 2.5rem !important;
                border-radius: 4px !important;
                border: 1px solid #C9BFA6 !important;
                border-top: 4px solid #6B1E2E !important;
                box-shadow: 0 2px 0 #E4DCC8, 0 8px 18px rgba(43, 38, 32, 0.08);
            }

        </style>
    """, unsafe_allow_html=True)


# DASHBOARD BACKGROUND
def style_background_dashboard():

    st.markdown("""
        <style>

            .stApp {
                background: #F5F0E6 !important;
            }

        </style>
    """, unsafe_allow_html=True)


# BASE LAYOUT
def style_base_layout():

    st.markdown("""
        <style>

            @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis&display=swap');
            @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');
            @import url('https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&display=swap');

            /* Hide Streamlit Top Bar */

            #MainMenu, footer, header {
                visibility: hidden;
            }

            .block-container {
                padding-top: 1.5rem !important;
            }

            /* Headings - kept exactly as the original */

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height: 1.1 !important;
                margin-bottom: 0rem !important;
                color: #452477 !important;
            }

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height: 0.9 !important;
                margin-bottom: 0rem !important;
                color: #6336A5 !important;
            }

            h3, h4 {
                font-family: 'Outfit', sans-serif !important;
                color: #44345C !important;
            }

            /* Body text - classical serif */

            p {
                font-family: 'EB Garamond', Georgia, serif !important;
                font-size: 1.15rem;
                line-height: 1.6;
                color: #2B2620 !important;
            }

            /* Primary Button - Navy */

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

            /* Secondary Button - Burgundy */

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

            /* Tertiary Button - Outlined Navy */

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

            /* Button Hover - a quiet change of tone, no movement */

            button[kind="primary"]:hover {
                background-color: #2E3C61 !important;
            }

            button[kind="secondary"]:hover {
                background-color: #86283C !important;
            }

            button[kind="tertiary"]:hover {
                background-color: #EDE6D3 !important;
            }

            /* Keep button text readable */

            button[kind="primary"] *,
            button[kind="secondary"] * {
                color: #FBF8F1 !important;
            }

            button[kind="tertiary"] * {
                color: #1F2A44 !important;
            }

        </style>
    """, unsafe_allow_html=True)


# DISPLAY LOGO
def display_logo():

    st.image("assets/logo.png", width=180)


# DISPLAY TEACHER IMAGE
def display_teacher_image():

    st.image("assets/teacher.png", use_container_width=True)


# DISPLAY STUDENT IMAGE
def display_student_image():

    st.image("assets/student.png", use_container_width=True)