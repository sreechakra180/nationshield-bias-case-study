import streamlit as st
import os
import tempfile
import time
from datetime import datetime
import pandas as pd
import numpy as np
from PIL import Image

# Import custom modules
from auth.aadhaar import AadhaarVerifier
from auth.voice import VoiceRecognizer
from auth.face import FaceRecognizer
from screening.voice_nationality import VoiceNationalityClassifier
from screening.face_nationality import FaceNationalityClassifier
from threat.scoring import ThreatScorer
from threat.watchlist import WatchlistManager
from data.db import Database

# Set page config
st.set_page_config(
    page_title="NATIONSHIELD AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize components
@st.cache_resource
def load_components():
    return {
        "aadhaar_verifier": AadhaarVerifier(),
        "voice_recognizer": VoiceRecognizer(),
        "face_recognizer": FaceRecognizer(),
        "voice_nationality": VoiceNationalityClassifier(),
        "face_nationality": FaceNationalityClassifier(),
        "threat_scorer": ThreatScorer(),
        "watchlist_manager": WatchlistManager(),
        "db": Database()
    }

components = load_components()

# App title and description
st.title("🛡️ NATIONSHIELD AI")
st.markdown("### National Security AI System - MVP")

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Select Module", [
    "Dashboard",
    "Authentication Hub",
    "Foreign National Screening",
    "Threat Assessment",
    "Watchlist Management",
    "Logs & Reports"
])

# Dashboard page
if page == "Dashboard":
    st.header("Security Dashboard")
    
    # Summary metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Active Threats", "3", "+1")
    
    with col2:
        st.metric("Screenings Today", "12", "+5")
    
    with col3:
        st.metric("Watchlist Matches", "1", "+1")
    
    # Recent threat logs
    st.subheader("Recent Threat Assessments")
    logs = components["db"].get_threat_logs(10)
    
    if logs:
        log_df = pd.DataFrame(logs)
        log_df = log_df[['timestamp', 'subject_name', 'nationality_face', 'nationality_voice', 'threat_level', 'watchlist_match']]
        log_df.columns = ['Timestamp', 'Subject', 'Face Nationality', 'Voice Nationality', 'Threat Level', 'Watchlist Match']
        
        # Color-code threat levels
        def highlight_threat(val):
            if val == 'high':
                return 'background-color: red; color: white'
            elif val == 'medium':
                return 'background-color: orange; color: black'
            elif val == 'low':
                return 'background-color: green; color: white'
            return ''
        
        st.dataframe(log_df.style.applymap(highlight_threat, subset=['Threat Level']))
    else:
        st.info("No threat assessments logged yet.")

# Authentication Hub page
elif page == "Authentication Hub":
    st.header("Authentication Hub")
    
    tab1, tab2 = st.tabs(["Aadhaar Verification", "Biometric Verification"])
    
    with tab1:
        st.subheader("Aadhaar Verification")
        
        aadhaar_id = st.text_input("Enter Aadhaar Number", placeholder="e.g., 999912345678")
        
        if st.button("Verify Aadhaar"):
            if aadhaar_id:
                with st.spinner("Verifying Aadhaar..."):
                    # Simulate processing time
                    time.sleep(1)
                    
                    # Verify Aadhaar
                    is_verified, user_data = components["aadhaar_verifier"].verify(aadhaar_id)
                    
                    if is_verified:
                        st.success("✅ Aadhaar Verified")
                        
                        # Display user details
                        st.json({
                            "name": user_data["name"],
                            "dob": user_data["dob"],
                            "address": user_data["address"],
                            "phone": user_data["phone"],
                            "is_citizen": user_data["is_citizen"]
                        })
                    else:
                        st.error("❌ Aadhaar Verification Failed")
            else:
                st.warning("Please enter an Aadhaar number")
    
    with tab2:
        st.subheader("Biometric Verification")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### Voice Recognition")
            voice_file = st.file_uploader("Upload Voice Sample", type=["wav", "mp3"])
            
            if voice_file:
                # Save uploaded file temporarily
                with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
                    tmp_file.write(voice_file.getvalue())
                    voice_path = tmp_file.name
                
                if st.button("Verify Voice"):
                    with st.spinner("Processing voice sample..."):
                        # Simulate processing time
                        time.sleep(2)
                        
                        # Verify voice
                        is_match, user_id, similarity = components["voice_recognizer"].verify_voice(voice_path)
                        
                        if is_match:
                            st.success(f"✅ Voice Match Found (Confidence: {similarity:.2f})")
                        else:
                            st.warning(f"❓ No Voice Match (Best Score: {similarity:.2f})")
        
        with col2:
            st.markdown("### Facial Recognition")
            face_file = st.file_uploader("Upload Face Image", type=["jpg", "jpeg", "png"])
            
            if face_file:
                # Display uploaded image
                image = Image.open(face_file)
                st.image(image, width=300)
                
                # Save uploaded file temporarily
                with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp_file:
                    tmp_file.write(face_file.getvalue())
                    face_path = tmp_file.name
                
                if st.button("Verify Face"):
                    with st.spinner("Processing face image..."):
                        # Simulate processing time
                        time.sleep(2)
                        
                        # Verify face
                        is_match, user_id, similarity = components["face_recognizer"].verify_face(face_path)
                        
                        if is_match:
                            st.success(f"✅ Face Match Found (Confidence: {similarity:.2f})")
                        else:
                            st.warning(f"❓ No Face Match (Best Score: {similarity:.2f})")

# Foreign National Screening page
elif page == "Foreign National Screening":
    st.header("Foreign National Screening")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Voice-Based Nationality ID")
        voice_file = st.file_uploader("Upload Voice Sample", type=["wav", "mp3"], key="voice_nat")
        
        if voice_file:
            # Save uploaded file temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
                tmp_file.write(voice_file.getvalue())
                voice_path = tmp_file.name
            
            if st.button("Analyze Voice"):
                with st.spinner("Analyzing voice nationality..."):
                    # Simulate processing time
                    time.sleep(3)
                    
                    # Predict nationality
                    result = components["voice_nationality"].predict_nationality(voice_path)
                    
                    if result:
                        st.success(f"Nationality Prediction: {result['nationality']} (Confidence: {result['confidence']:.2f})")
                        
                        # Display confidence for each nationality
                        confidences = result['confidences']
                        conf_df = pd.DataFrame({
                            'Nationality': list(confidences.keys()),
                            'Confidence': list(confidences.values())
                        })
                        conf_df = conf_df.sort_values('Confidence', ascending=False)
                        
                        st.bar_chart(conf_df.set_index('Nationality'))
                    else:
                        st.error("Failed to analyze voice sample")
    
    with col2:
        st.subheader("Face-Based Nationality ID")
        face_file = st.file_uploader("Upload Face Image", type=["jpg", "jpeg", "png"], key="face_nat")
        
        if face_file:
            # Display uploaded image
            image = Image.open(face_file)
            st.image(image, width=300)
            
            # Save uploaded file temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp_file:
                tmp_file.write(face_file.getvalue())
                face_path = tmp_file.name
            
            if st.button("Analyze Face"):
                with st.spinner("Analyzing face nationality..."):
                    # Simulate processing time
                    time.sleep(3)
                    
                    # Predict nationality
                    result = components["face_nationality"].predict_nationality(face_path)
                    
                    if result:
                        st.success(f"Nationality Prediction: {result['nationality']} (Confidence: {result['confidence']:.2f})")
                        
                        # Display confidence for each nationality
                        confidences = result['confidences']
                        conf_df = pd.DataFrame({
                            'Nationality': list(confidences.keys()),
                            'Confidence': list(confidences.values())
                        })
                        conf_df = conf_df.sort_values('Confidence', ascending=False)
                        
                        st.bar_chart(conf_df.set_index('Nationality'))
                    else:
                        st.error("Failed to analyze face image")

# Threat Assessment page
elif page == "Threat Assessment":
    st.header("Threat Assessment")
    
    st.markdown("""
    This module combines all data sources to generate a comprehensive threat assessment.
    Upload voice and face samples, and optionally provide Aadhaar details for verification.
    """)
    
    # Input form
    with st.form("threat_assessment_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            subject_name = st.text_input("Subject Name", placeholder="Enter name if known")
            aadhaar_id = st.text_input("Aadhaar Number (Optional)", placeholder="e.g., 999912345678")
            notes = st.text_area("Notes", placeholder="Additional observations")
        
        with col2:
            voice_file = st.file_uploader("Upload Voice Sample", type=["wav", "mp3"])
            face_file = st.file_uploader("Upload Face Image", type=["jpg", "jpeg", "png"])
        
        submit_button = st.form_submit_button("Run Threat Assessment")
    
    if submit_button:
        if not voice_file and not face_file:
            st.error("Please upload at least one biometric sample (voice or face)")
        else:
            with st.spinner("Running comprehensive threat assessment..."):
                # Save uploaded files temporarily
                voice_path = None
                face_path = None
                
                if voice_file:
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
                        tmp_file.write(voice_file.getvalue())
                        voice_path = tmp_file.name
                
                if face_file:
                    # Display uploaded image
                    image = Image.open(face_file)
                    st.image(image, width=200)
                    
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp_file:
                        tmp_file.write(face_file.getvalue())
                        face_path = tmp_file.name
                
                # Simulate processing time
                time.sleep(3)
                
                # 1. Aadhaar verification
                aadhaar_verified = False
                user_data = None
                
                if aadhaar_id:
                    aadhaar_verified, user_data = components["aadhaar_verifier"].verify(aadhaar_id)
                    if user_data:
                        subject_name = user_data["name"]
                
                # 2. Biometric verification
                voice_match = False
                face_match = False
                
                if voice_path:
                    voice_match, _, _ = components["voice_recognizer"].verify_voice(voice_path)
                
                if face_path:
                    face_match, _, _ = components["face_recognizer"].verify_face(face_path)
                
                # 3. Nationality prediction
                voice_nationality = {"nationality": "Unknown", "confidence": 0}
                face_nationality = {"nationality": "Unknown", "confidence": 0}
                
                if voice_path:
                    voice_nationality = components["voice_nationality"].predict_nationality(voice_path)
                
                if face_path:
                    face_nationality = components["face_nationality"].predict_nationality(face_path)
                
                # 4. Watchlist check
                watchlist_match = False
                watchlist_details = None
                
                if voice_path or face_path:
                    watchlist_match, watchlist_details = components["watchlist_manager"].check_watchlist_match(face_path, voice_path)
                
                # 5. Threat scoring
                threat_result = components["threat_scorer"].calculate_threat_score(
                    aadhaar_verified,
                    voice_nationality,
                    face_nationality,
                    watchlist_match,
                    voice_match,
                    face_match
                )
                
                # 6. Log assessment
                if subject_name:
                    components["threat_scorer"].log_threat_assessment(
                        subject_name,
                        aadhaar_id or "Unknown",
                        voice_nationality.get("nationality", "Unknown"),
                        face_nationality.get("nationality", "Unknown"),
                        threat_result["score"],
                        threat_result["level"],
                        watchlist_match,
                        notes
                    )
                
                # Display results
                st.header("Threat Assessment Results")
                
                # Threat level indicator
                threat_level = threat_result["level"]
                threat_score = threat_result["score"]
                
                if threat_level == "high":
                    st.error(f"⚠️ HIGH THREAT LEVEL - Score: {threat_score:.2f}")
                elif threat_level == "medium":
                    st.warning(f"⚠️ MEDIUM THREAT LEVEL - Score: {threat_score:.2f}")
                else:
                    st.success(f"✅ LOW THREAT LEVEL - Score: {threat_score:.2f}")
                
                # Watchlist match alert
                if watchlist_match and watchlist_details:
                    st.error(f"⚠️ WATCHLIST MATCH: {watchlist_details['name']} - {watchlist_details['nationality']} - Threat Level: {watchlist_details['threat_level']}")
                
                # Results summary
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("Identity Verification")
                    st.markdown(f"**Subject Name:** {subject_name or 'Unknown'}")
                    st.markdown(f"**Aadhaar Verification:** {'✅ Verified' if aadhaar_verified else '❌ Not Verified'}")
                    st.markdown(f"**Voice Match:** {'✅ Match Found' if voice_match else '❌ No Match'}")
                    st.markdown(f"**Face Match:** {'✅ Match Found' if face_match else '❌ No Match'}")
                
                with col2:
                    st.subheader("Nationality Assessment")
                    st.markdown(f"**Voice Nationality:** {voice_nationality.get('nationality', 'Unknown')} ({voice_nationality.get('confidence', 0):.2f})")
                    st.markdown(f"**Face Nationality:** {face_nationality.get('nationality', 'Unknown')} ({face_nationality.get('confidence', 0):.2f})")
                
                # Threat factors
                st.subheader("Threat Factors")
                factors = threat_result["factors"]
                
                factor_df = pd.DataFrame({
                    'Factor': [
                        'No Aadhaar Verification',
                        'No Voice Match',
                        'No Face Match',
                        'Foreign Voice Detected',
                        'Foreign Face Detected',
                        'Watchlist Match'
                    ],
                    'Status': [
                        '✅' if factors['aadhaar_verified'] else '❌',
                        '✅' if factors['voice_match'] else '❌',
                        '✅' if factors['face_match'] else '❌',
                        '❌' if factors['voice_nationality'] == 'Indian' else '⚠️',
                        '❌' if factors['face_nationality'] == 'Indian' else '⚠️',
                        '❌' if not factors['watchlist_match'] else '⚠️'
                    ]
                })
                
                st.table(factor_df)
                
                # Interrogation recommendations
                st.subheader("Interrogation Recommendations")
                
                if threat_level == "high":
                    st.markdown("""
                    - 🚨 **Immediate Detention Recommended**
                    - 👮 Conduct thorough background check
                    - 🔍 Detailed interrogation required
                    - 📱 Check all electronic devices
                    - 🗣️ Use advanced interrogation techniques
                    """)
                elif threat_level == "medium":
                    st.markdown("""
                    - ⚠️ **Extended Screening Recommended**
                    - 👮 Verify travel history and purpose
                    - 🔍 Secondary questioning advised
                    - 📱 Basic device check
                    - 🗣️ Standard interrogation protocol
                    """)
                else:
                    st.markdown("""
                    - ✅ **Standard Processing Recommended**
                    - 👮 Routine verification sufficient
                    - 🔍 No additional screening needed
                    - 📱 No device check required
                    - 🗣️ Basic questioning only
                    """)

# Watchlist Management page
elif page == "Watchlist Management":
    st.header("Watchlist Management")
    
    tab1, tab2 = st.tabs(["View Watchlist", "Import Watchlist"])
    
    with tab1:
        st.subheader("Current Watchlist")
        
        watchlist = components["watchlist_manager"].load_watchlist()
        
        if watchlist:
            watchlist_df = pd.DataFrame([
                {
                    'Name': w['name'],
                    'Nationality': w['nationality'],
                    'Threat Level': w['threat_level']
                }
                for w in watchlist
            ])
            
            # Color-code threat levels
            def highlight_threat(val):
                if val == 'High':
                    return 'background-color: red; color: white'
                elif val == 'Medium':
                    return 'background-color: orange; color: black'
                return ''
            
            st.dataframe(watchlist_df.style.applymap(highlight_threat, subset=['Threat Level']))
        else:
            st.info("No entries in the watchlist.")
    
    with tab2:
        st.subheader("Import Watchlist from CSV")
        
        st.markdown("""
        Upload a CSV file with the following columns:
        - name
        - nationality
        - threat_level
        - face_path
        - voice_path
        """)
        
        csv_file = st.file_uploader("Upload Watchlist CSV", type=["csv"])
        
        if csv_file:
            # Save uploaded file temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as tmp_file:
                tmp_file.write(csv_file.getvalue())
                csv_path = tmp_file.name
            
            if st.button("Import Watchlist"):
                with st.spinner("Importing watchlist..."):
                    # Simulate processing time
                    time.sleep(2)
                    
                    # Import watchlist
                    count = components["watchlist_manager"].import_from_csv(csv_path)
                    
                    if count > 0:
                        st.success(f"Successfully imported {count} watchlist entries")
                    else:
                        st.error("Failed to import watchlist")

# Logs & Reports page
elif page == "Logs & Reports":
    st.header("Logs & Reports")
    
    # Date filter
    col1, col2 = st.columns(2)
    
    with col1:
        start_date = st.date_input("Start Date", datetime.now())
    
    with col2:
        end_date = st.date_input("End Date", datetime.now())
    
    # Threat level filter
    threat_level = st.multiselect("Threat Level", ["low", "medium", "high"], default=["low", "medium", "high"])
    
    if st.button("Generate Report"):
        with st.spinner("Generating report..."):
            # Simulate processing time
            time.sleep(2)
            
            # Get threat logs
            logs = components["db"].get_threat_logs(50)
            
            if logs:
                # Filter logs (in a real implementation, this would be done in the database query)
                filtered_logs = [log for log in logs if log['threat_level'] in threat_level]
                
                if filtered_logs:
                    log_df = pd.DataFrame(filtered_logs)
                    log_df = log_df[['timestamp', 'subject_name', 'aadhaar_id', 'nationality_face', 'nationality_voice', 'threat_score', 'threat_level', 'watchlist_match']]
                    log_df.columns = ['Timestamp', 'Subject', 'Aadhaar ID', 'Face Nationality', 'Voice Nationality', 'Threat Score', 'Threat Level', 'Watchlist Match']
                    
                    # Color-code threat levels
                    def highlight_threat(val):
                        if val == 'high':
                            return 'background-color: red; color: white'
                        elif val == 'medium':
                            return 'background-color: orange; color: black'
                        elif val == 'low':
                            return 'background-color: green; color: white'
                        return ''
                    
                    st.dataframe(log_df.style.applymap(highlight_threat, subset=['Threat Level']))
                    
                    # Summary statistics
                    st.subheader("Summary Statistics")
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric("Total Assessments", len(filtered_logs))
                    
                    with col2:
                        high_threats = sum(1 for log in filtered_logs if log['threat_level'] == 'high')
                        st.metric("High Threats", high_threats)
                    
                    with col3:
                        watchlist_matches = sum(1 for log in filtered_logs if log['watchlist_match'])
                        st.metric("Watchlist Matches", watchlist_matches)
                    
                    # Nationality distribution
                    st.subheader("Nationality Distribution")
                    
                    voice_nationalities = [log['nationality_voice'] for log in filtered_logs]
                    face_nationalities = [log['nationality_face'] for log in filtered_logs]
                    
                    voice_nat_counts = pd.Series(voice_nationalities).value_counts()
                    face_nat_counts = pd.Series(face_nationalities).value_counts()
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("**Voice Nationality**")
                        st.bar_chart(voice_nat_counts)
                    
                    with col2:
                        st.markdown("**Face Nationality**")
                        st.bar_chart(face_nat_counts)
                else:
                    st.info("No logs match the selected filters.")
            else:
                st.info("No threat assessment logs available.")