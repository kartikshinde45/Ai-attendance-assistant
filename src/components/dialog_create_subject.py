
import streamlit as st
from src.database.db import create_subject


@st.dialog("Create New Subject")
def create_subject_dialog(teacher_id):

    # Change dialog font colour to white
    st.markdown("""
        <style>
        /* Dialog title */
        div[data-testid="stDialog"] h1 {
            color: #FFFFFF !important;
        }

        /* All dialog text and labels */
        div[data-testid="stDialog"] p,
        div[data-testid="stDialog"] label,
        div[data-testid="stDialog"] span {
            color: #FFFFFF !important;
        }

        /* Input text */
        div[data-testid="stDialog"] input {
            color: #FFFFFF !important;
            -webkit-text-fill-color: #FFFFFF !important;
        }

        /* Placeholder text */
        div[data-testid="stDialog"] input::placeholder {
            color: #D1D5DB !important;
            opacity: 1;
        }

        /* Button text */
        div[data-testid="stDialog"] button {
            color: #FFFFFF !important;
        }
        </style>
    """, unsafe_allow_html=True)

    st.write("Enter the details of new subject")

    sub_id = st.text_input(
        "Subject Code",
        placeholder="CS101"
    )

    sub_name = st.text_input(
        "Subject Name",
        placeholder="Introduction to Computer Science"
    )

    sub_section = st.text_input(
        "Section",
        placeholder="A"
    )

    if st.button("Create Subject Now", type="primary", width="stretch"):

        if sub_id and sub_name and sub_section:
            try:
                create_subject(sub_id, sub_name, sub_section, teacher_id)
                st.toast("Subject Created Successfully!")
                st.rerun()

            except Exception as e:
                st.error(f"Error: {str(e)}")

        else:
            st.warning("Please fill all the fields")
