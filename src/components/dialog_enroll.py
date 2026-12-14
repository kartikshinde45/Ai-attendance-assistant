
import streamlit as st
from src.database.db import enroll_student_to_subject
from src.database.config import supabase
import time


@st.dialog("Enroll in Subject")
def enroll_dialog():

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

        div[data-testid="stDialog"] input {
            color: #FFFFFF !important;
            background-color: #262626 !important;
        }

        div[data-testid="stDialog"] input::placeholder {
            color: #AAAAAA !important;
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

    st.write('Enter the subject code provided by your teacher to enroll')

    join_code = st.text_input(
        'Subject Code',
        placeholder='Eg. CS101'
    )

    if st.button('Enroll now', type='primary', width='stretch'):

        if join_code:
            res = supabase.table('subjects').select(
                'subject_id, name, subject_code'
            ).eq('subject_code', join_code).execute()

            if res.data:
                subject = res.data[0]
                student_id = st.session_state.student_data['student_id']

                check = supabase.table('subject_students').select(
                    '*'
                ).eq(
                    'subject_id', subject['subject_id']
                ).eq(
                    'student_id', student_id
                ).execute()

                if check.data:
                    st.warning('You are already enrolled in this program')

                else:
                    enroll_student_to_subject(
                        student_id,
                        subject['subject_id']
                    )

                    st.success('Succesfully enrolled!')
                    time.sleep(1)
                    st.rerun()

            else:
                st.error('Invalid subject code')

        else:
            st.warning('Please enter a subject code')
