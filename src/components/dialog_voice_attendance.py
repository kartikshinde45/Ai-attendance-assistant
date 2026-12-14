
import streamlit as st
import pandas as pd

from datetime import datetime

from src.pipelines.voice_pipeline import process_bulk_audio
from src.database.config import supabase
from src.components.dialog_attendance_results import show_attendance_result


@st.dialog("Voice Attendance", width="medium")
def voice_attendance_dialog(selected_subject_id):

    st.markdown("""
        <style>
        div[data-testid="stDialog"] > div {
            background-color: #111827 !important;
            border-radius: 16px !important;
            border: 1px solid #374151 !important;
            padding: 12px !important;
        }

        div[data-testid="stDialog"] h1,
        div[data-testid="stDialog"] h2,
        div[data-testid="stDialog"] h3,
        div[data-testid="stDialog"] p,
        div[data-testid="stDialog"] label,
        div[data-testid="stDialog"] span {
            color: white !important;
        }

        div[data-testid="stDialog"] button {
            border-radius: 9px !important;
            font-weight: 600 !important;
        }

        div[data-testid="stDialog"] [data-testid="stVerticalBlock"] {
            gap: 0.5rem !important;
        }

        div[data-testid="stDialog"] [data-testid="stAudioInput"] {
            background-color: #1f2937 !important;
            border-radius: 10px !important;
            padding: 8px !important;
        }

        div[data-testid="stDialog"] [data-testid="stAlert"] {
            border-radius: 9px !important;
        }
        </style>
    """, unsafe_allow_html=True)

    # Header
    st.markdown("""
        <div style="
            background:linear-gradient(135deg,#1e3a8a,#2563eb);
            padding:12px 16px;
            border-radius:11px;
            margin-bottom:8px;
        ">
            <h3 style="color:white;margin:0;font-size:19px;">
                🎙️ Voice Attendance
            </h3>
            <p style="color:#dbeafe;margin:4px 0 0;font-size:12px;">
                AI-powered student attendance using voice recognition.
            </p>
        </div>
    """, unsafe_allow_html=True)

    # Horizontal layout
    left_col, right_col = st.columns([1, 1.3], gap="small")

    with left_col:

        st.markdown("### 📋 Instructions")

        st.info(
            "Record classroom audio containing students saying "
            "'I am present'. AI will identify registered voice profiles."
        )

    with right_col:

        st.markdown("### 🎤 Record Audio")

        audio_data = st.audio_input(
            "Classroom audio",
            key="voice_attendance_audio"
        )

    # Analyze button
    if st.button(
        "🔍 Analyze Voice Attendance",
        width="stretch",
        type="primary"
    ):

        if audio_data is None:
            st.warning("Please record audio first.")

        else:
            try:
                with st.spinner("Analyzing classroom audio..."):

                    enrolled_res = (
                        supabase.table("subject_students")
                        .select("*, students(*)")
                        .eq("subject_id", selected_subject_id)
                        .execute()
                    )

                    enrolled_students = enrolled_res.data

                    if not enrolled_students:
                        st.warning("No students enrolled in this subject.")
                        return

                    candidates_dict = {
                        s["students"]["student_id"]:
                        s["students"]["voice_embedding"]
                        for s in enrolled_students
                        if s.get("students")
                        and s["students"].get("voice_embedding")
                    }

                    if not candidates_dict:
                        st.error("No registered voice profiles found.")
                        return

                    audio_bytes = audio_data.read()

                    detected_scores = process_bulk_audio(
                        audio_bytes,
                        candidates_dict
                    )

                    results = []
                    attendance_to_log = []

                    current_timestamp = datetime.now().strftime(
                        "%Y-%m-%dT%H:%M:%S"
                    )

                    for node in enrolled_students:

                        student = node["students"]

                        score = detected_scores.get(
                            student["student_id"], 0.0
                        )

                        is_present = bool(score > 0)

                        results.append({
                            "Name": student["name"],
                            "ID": student["student_id"],
                            "Source": score if is_present else "-",
                            "Status": (
                                "✅ Present"
                                if is_present
                                else "❌ Absent"
                            )
                        })

                        attendance_to_log.append({
                            "student_id": student["student_id"],
                            "subject_id": selected_subject_id,
                            "timestamp": current_timestamp,
                            "is_present": is_present
                        })

                    st.session_state.voice_attendance_results = (
                        pd.DataFrame(results),
                        attendance_to_log
                    )

                st.success("Voice analysis completed!")

            except Exception as e:
                st.error(f"Voice analysis failed: {str(e)}")

    # Results
    if st.session_state.get("voice_attendance_results"):

        st.divider()
        st.markdown("### 📊 Attendance Results")

        df_results, logs = st.session_state.voice_attendance_results

        show_attendance_result(df_results, logs)
