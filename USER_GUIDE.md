# NATIONSHIELD AI - User Guide

## Overview

NATIONSHIELD AI is a national security system prototype that combines biometric authentication, nationality screening, and threat assessment in a single interface. This MVP demonstrates core functionality while prioritizing simplicity over scalability.

## Getting Started

1. **Installation**:
   ```
   pip install -r requirements.txt
   ```

2. **Running the Application**:
   ```
   python run.py
   ```
   The application will be available at http://localhost:8501

## Core Features

### 1. Authentication Hub

- **Aadhaar Verification**: Enter an Aadhaar number to verify identity against the mock database.
  - Test with sample IDs:  999912345679
  
- **Voice Recognition**: Upload a voice sample (.wav or .mp3) to verify identity.
  - The system compares voice embeddings against stored samples.
  
- **Facial Recognition**: Upload a face image (.jpg, .jpeg, .png) to verify identity.
  - The system compares face embeddings against stored samples.

### 2. Foreign National Screening

- **Voice-Based Nationality ID**: Upload a voice sample to predict nationality.
  - The system analyzes speech patterns to identify nationality with confidence scores.
  
- **Face-Based Nationality ID**: Upload a face image to predict nationality.
  - The system analyzes facial features to identify nationality with confidence scores.

### 3. Threat Assessment

- **Comprehensive Analysis**: Upload voice and face samples, optionally with Aadhaar details.
  - The system combines all data sources to generate a threat assessment.
  
- **Threat Scoring**: Based on identity verification, nationality assessment, and watchlist checks.
  - Threat levels: Low, Medium, High
  
- **Interrogation Recommendations**: Based on threat level assessment.

### 4. Watchlist Management

- **View Watchlist**: See all individuals on the watchlist with their threat levels.
  
- **Import Watchlist**: Upload a CSV file with watchlist entries.
  - Required columns: name, nationality, threat_level, face_path, voice_path

### 5. Logs & Reports

- **View Threat Logs**: Filter by date range and threat level.
  
- **Summary Statistics**: Total assessments, high threats, watchlist matches.
  
- **Nationality Distribution**: Visual breakdown of detected nationalities.

## Sample Workflows

### Foreigner Screening

1. Navigate to "Foreign National Screening"
2. Upload a voice sample and/or face image
3. Click "Analyze Voice" or "Analyze Face"
4. View nationality prediction with confidence scores
5. For comprehensive assessment, go to "Threat Assessment" and upload the same samples

### Citizen Check

1. Navigate to "Authentication Hub"
2. Enter an Aadhaar number in the "Aadhaar Verification" tab
3. Click "Verify Aadhaar"
4. For biometric verification, upload voice/face samples in the "Biometric Verification" tab
5. For comprehensive assessment, go to "Threat Assessment" and provide all details

### Threat Alert

1. Navigate to "Threat Assessment"
2. Upload voice and face samples that match watchlist entries
3. Click "Run Threat Assessment"
4. If a match is found, a "WATCHLIST MATCH" alert will appear with details

## Limitations

- **Mock Data**: The system uses pre-loaded test data, not real Aadhaar or immigration databases.
- **Model Accuracy**: Pre-trained models with approximately 70% accuracy.
- **Infrastructure**: Runs on a single machine with limited concurrent user support.
- **Security**: Basic protection without encryption.
- **Geographic Scope**: Limited testing region.

## Troubleshooting

- **Database Issues**: If the database fails to initialize, delete the `data/db/nationshield.db` file and restart.
- **Sample Files**: Sample voice and face files are available in the `data/mock` directory.
- **Model Loading**: First-time model loading may take a few minutes.

## Next Steps

- Real Aadhaar API integration
- Custom model training on Indian demographic data
- Cloud scaling implementation
- Ethical audits for bias mitigation