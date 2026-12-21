import streamlit as st
import time

from src.ui.base_layout import (
    style_background_dashboard,
    style_base_layout
)

from src.components.header import header_dashboard
from src.components.footer import footer_dashboard

from PIL import Image
import numpy as np

from src.pipelines.face_pipeline import (
    predict_attendance,
    get_face_embeddings,
    train_classifier
)

from src.pipelines.voice_pipeline import get_voice_embedding

from src.database.db import (
    get_all_students,
    create_student,
    get_student_subjects,
    get_student_attendance,
    unenroll_student_to_subject
)

from src.components.dialog_enroll import enroll_dialog
from src.components.subject_card import subject_card


# ==========================================
# STUDENT DASHBOARD
# ==========================================

def student_dashboard():

    student_data = st.session_state.student_data
    student_id = student_data['student_id']

    c1, c2 = st.columns(
        2,
        vertical_alignment='center',
        gap='xxlarge'
    )

    with c1:
        header_dashboard()

    with c2:
        st.subheader(f"Welcome, {student_data['name']}")

        if st.button(
            "Logout",
            type='secondary',
            key='loginbackbtn',
            shortcut="control+backspace"
        ):
            st.session_state['is_logged_in'] = False
            st.session_state['show_registration'] = False

            del st.session_state.student_data

            st.rerun()

    st.space()

    c1, c2 = st.columns(2)

    with c1:
        st.header('Your Enrolled Subjects')

    with c2:
        if st.button(
            'Enroll in Subject',
            type='primary',
            width='stretch'
        ):
            enroll_dialog()

    st.divider()

    with st.spinner('Loading your enrolled subjects..'):
        subjects = get_student_subjects(student_id)
        logs = get_student_attendance(student_id)

    # Calculate attendance statistics
    stats_map = {}

    for log in logs:

        sid = log['subject_id']

        if sid not in stats_map:
            stats_map[sid] = {
                "total": 0,
                "attended": 0
            }

        stats_map[sid]['total'] += 1

        if log.get('is_present'):
            stats_map[sid]['attended'] += 1

    # Display enrolled subjects
    cols = st.columns(2)

    for i, sub_node in enumerate(subjects):

        sub = sub_node['subjects']
        sid = sub['subject_id']

        stats = stats_map.get(
            sid,
            {"total": 0, "attended": 0}
        )

        def unenroll_button(subject_id, subject_name):

            if st.button(
                "Unenroll from this course",
                type='tertiary',
                width='stretch',
                icon=':material/delete_forever:',
                key=f"unenroll_{subject_id}"
            ):
                unenroll_student_to_subject(
                    student_id,
                    subject_id
                )

                st.toast(
                    f"Unenrolled from {subject_name} successfully!"
                )

                st.rerun()

        with cols[i % 2]:

            subject_card(
                name=sub['name'],
                code=sub['subject_code'],
                section=sub['section'],

                stats=[
                    ('📅', 'Total', stats['total']),
                    ('✅', 'Attended', stats['attended']),
                ],

                footer_callback=lambda sid=sid, name=sub['name']:
                    unenroll_button(sid, name)
            )

    footer_dashboard()


# ==========================================
# NEW STUDENT REGISTRATION
# ==========================================

def student_registration():

    st.header(
        'Register New Student',
        text_alignment='center'
    )

    if st.button(
        "Back to Student Login",
        key="back_to_student_login"
    ):
        st.session_state.show_registration = False
        st.rerun()

    st.divider()

    with st.container(border=True):

        st.subheader("Student Details")

        new_name = st.text_input(
            "Enter your full name",
            placeholder="Enter student name",
            key="register_student_name"
        )

        st.divider()

        # Face enrollment
        st.subheader("Face Enrollment")

        st.info(
            "Position your face clearly in the center "
            "and capture a photo."
        )

        registration_photo = st.camera_input(
            "Capture your registration photo",
            key="registration_camera"
        )

        st.divider()

        # Optional voice enrollment
        st.subheader("Voice Enrollment (Optional)")

        st.info(
            "Record your voice to enable voice-based attendance."
        )

        audio_data = st.audio_input(
            "Record a short phrase: I am present.",
            key="registration_audio"
        )

        st.space()

        # Create account
        if st.button(
            "Create Account",
            type="primary",
            width="stretch",
            key="create_student_account"
        ):

            if not new_name.strip():
                st.warning("Please enter your full name.")
                return

            if registration_photo is None:
                st.warning("Please capture your face photo.")
                return

            try:

                with st.spinner("Creating student profile..."):

                    # Convert photo into an RGB array
                    img = np.array(
                        Image.open(
                            registration_photo
                        ).convert("RGB")
                    )

                    # Extract face embeddings
                    encodings = get_face_embeddings(img)

                    if encodings is None or len(encodings) == 0:
                        st.error(
                            "Face not detected. "
                            "Please capture another photo."
                        )
                        return

                    if len(encodings) > 1:
                        st.warning(
                            "Multiple faces detected. "
                            "Only one face is allowed."
                        )
                        return

                    face_emb = encodings[0].tolist()
                    voice_emb = None

                    # Extract voice embedding if recorded
                    if audio_data is not None:

                        voice_emb = get_voice_embedding(
                            audio_data.getvalue()
                        )

                        # Convert NumPy data for Supabase JSON storage
                        if isinstance(voice_emb, np.ndarray):
                            voice_emb = voice_emb.tolist()

                    # Save student in Supabase
                    response_data = create_student(
                        new_name.strip(),
                        face_embedding=face_emb,
                        voice_embedding=voice_emb
                    )

                    if not response_data:
                        st.error(
                            "Unable to save student profile. "
                            "Please try again."
                        )
                        return

                    # Get the newly created student record
                    student = response_data[0]

                    # Update the face classifier
                    try:
                        train_classifier()

                    except Exception as e:
                        st.warning(
                            "Your profile was saved, but the "
                            "face classifier could not be updated."
                        )
                        st.error(str(e))
                        return

                    # Save student session
                    st.session_state.is_logged_in = True
                    st.session_state.user_role = 'student'
                    st.session_state.student_data = student
                    st.session_state.show_registration = False

                    st.toast(
                        f"Profile created successfully! "
                        f"Welcome {new_name.strip()}!"
                    )

                    time.sleep(1)
                    st.rerun()

            except Exception as e:
                st.error(f"Registration failed: {e}")


# ==========================================
# STUDENT LOGIN SCREEN
# ==========================================

def student_screen():

    style_background_dashboard()
    style_base_layout()

    # Open dashboard if student is logged in
    if "student_data" in st.session_state:
        student_dashboard()
        return

    # Initialize registration state
    if "show_registration" not in st.session_state:
        st.session_state.show_registration = False

    # Header
    c1, c2 = st.columns(
        2,
        vertical_alignment='center',
        gap='xxlarge'
    )

    with c1:
        header_dashboard()

    with c2:

        if st.button(
            "Go Back To Home",
            type='secondary',
            key='loginbackbtn',
            shortcut="control+backspace"
        ):
            st.session_state['login_type'] = None
            st.session_state.show_registration = False
            st.rerun()

    # Open registration page
    if st.session_state.show_registration:

        student_registration()
        footer_dashboard()
        return

    # Existing student login
    st.header(
        'Login Using FaceID',
        text_alignment='center'
    )

    # New student registration button
    if st.button(
        "New Student? Register Here",
        type="primary",
        width="stretch",
        key="new_student_register"
    ):
        st.session_state.show_registration = True
        st.rerun()

    st.space()

    # FaceID camera
    photo_source = st.camera_input(
        "Position your face in the center",
        key="student_login_camera"
    )

    if photo_source is not None:

        try:

            img = np.array(
                Image.open(photo_source).convert("RGB")
            )

            with st.spinner('AI is scanning..'):

                detected, all_ids, num_faces = (
                    predict_attendance(img)
                )

                if num_faces == 0:

                    st.warning('Face not found!')

                elif num_faces > 1:

                    st.warning('Multiple faces found.')

                elif detected:

                    student_id = list(detected.keys())[0]

                    all_students = get_all_students()

                    student = next(
                        (
                            s for s in all_students
                            if s['student_id'] == student_id
                        ),
                        None
                    )

                    if student:

                        st.session_state.is_logged_in = True
                        st.session_state.user_role = 'student'
                        st.session_state.student_data = student

                        st.toast(
                            f"Welcome Back {student['name']}"
                        )

                        time.sleep(1)
                        st.rerun()

                    else:

                        st.warning(
                            "Student profile not found."
                        )

                else:

                    st.warning(
                        "Face not recognized. "
                        "If you are a new student, "
                        "select Register Here."
                    )

        except Exception as e:
            st.error(f"Login failed: {e}")

    footer_dashboard()