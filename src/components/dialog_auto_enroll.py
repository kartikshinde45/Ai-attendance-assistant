
import streamlit as st
from src.database.db import enroll_student_to_subject
from src.database.config import supabase
import time


@st.dialog("Quick Enrollment")
def auto_enroll_dialog(subject_code):
    student_id = st.session_state.student_data['student_id']

    # Dialog styling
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

        div[data-testid="stDialog"] [data-testid="stAlert"] {
            background-color: #262626 !important;
            color: #FFFFFF !important;
        }

        div[data-testid="stDialog"] [data-testid="stAlert"] p {
            color: #FFFFFF !important;
        }

        div[data-testid="stDialog"] button {
            color: #FFFFFF;
        }
        </style>
    """, unsafe_allow_html=True)

    res = supabase.table('subjects').select(
        'subject_id, name'
    ).eq('subject_code', subject_code).execute()

    if not res.data:
        st.error('Subject Code not found!')
        if st.button('Close'):
            st.query_params.clear()
            st.rerun()
        return

    subject = res.data[0]

    check = supabase.table('subject_students').select('*').eq(
        'subject_id', subject['subject_id']
    ).eq('student_id', student_id).execute()

    if check.data:
        st.info('You are already enrolled!')
        if st.button('Got it!'):
            st.query_params.clear()
            st.rerun()
        return

    st.markdown(
        f"Would you like to enroll in **{subject['name']}**?"
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button('No thanks'):
            st.query_params.clear()
            st.rerun()

    with col2:
        if st.button('Yes enroll now!', type='primary', width='stretch'):
            enroll_student_to_subject(
                student_id, subject['subject_id']
            )
            st.success('Joined successfully!')
            st.query_params.clear()
            time.sleep(2)
            st.rerun()
