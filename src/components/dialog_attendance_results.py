
import streamlit as st
import time

from src.database.db import create_attendance


def show_attendance_result(df, logs):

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

        div[data-testid="stDialog"] button {
            color: #FFFFFF !important;
        }

        div[data-testid="stDialog"] [data-testid="stDataFrame"] {
            background-color: #262626 !important;
        }
        </style>
    """, unsafe_allow_html=True)

    st.write("Please review attendance before confirming.")

    st.dataframe(df, hide_index=True, width="stretch")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Discard", width="stretch"):
            st.session_state.voice_attendance_results = None
            st.session_state.attendance_images = []
            st.rerun()

    with col2:
        if st.button("Confirm & Save", width="stretch", type="primary"):

            try:
                # Debug attendance data
                st.write("Attendance data:", logs)

                # Save to Supabase
                result = create_attendance(logs)

                if not result:
                    st.warning("No records were returned. Check database insertion.")

                else:
                    st.success("Attendance saved successfully!")
                    st.session_state.attendance_images = []
                    st.session_state.voice_attendance_results = None
                    time.sleep(1)
                    st.rerun()

            except Exception as e:
                st.error(f"Sync failed: {str(e)}")
                st.exception(e)


@st.dialog("Attendance Reports")
def attendance_result_dialog(df, logs):
    show_attendance_result(df, logs)
