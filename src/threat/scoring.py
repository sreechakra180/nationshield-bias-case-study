import numpy as np
from data.db import Database

class ThreatScorer:
    """Rule-based threat scoring system"""
    
    def __init__(self):
        self.db = Database()
        
        # Define threat levels
        self.threat_levels = {
            'low': (0, 0.4),
            'medium': (0.4, 0.7),
            'high': (0.7, 1.0)
        }
        
        # Define nationality risk factors (for MVP only)
        self.nationality_risk = {
            'Indian': 0.1,
            'Arabic': 0.5,
            'Chinese': 0.4,
            'European': 0.3,
            'African': 0.3,
            'French': 0.3,
            'English': 0.3,
            'North Korean': 0.8,
            'Pakistani': 0.7,
            'Russian': 0.6,
            'Saudi': 0.5,
            'Syrian': 0.7
        }
    
    def calculate_threat_score(self, aadhaar_verified, voice_nationality, face_nationality, 
                              watchlist_match=False, voice_match=False, face_match=False):
        """
        Calculate threat score based on rules
        
        Args:
            aadhaar_verified (bool): Whether Aadhaar verification passed
            voice_nationality (dict): Voice nationality prediction
            face_nationality (dict): Face nationality prediction
            watchlist_match (bool): Whether subject matches watchlist
            voice_match (bool): Whether voice matches a registered citizen
            face_match (bool): Whether face matches a registered citizen
            
        Returns:
            dict: Threat assessment with score and level
        """
        # Base score
        score = 0.2
        
        # Watchlist match is highest priority
        if watchlist_match:
            score = 0.9
        else:
            # Aadhaar verification
            if not aadhaar_verified:
                score += 0.3
            
            # Voice and face match
            if not voice_match:
                score += 0.15
            if not face_match:
                score += 0.15
            
            # Nationality risk
            voice_nat = voice_nationality.get('nationality', 'Unknown')
            face_nat = face_nationality.get('nationality', 'Unknown')
            
            voice_risk = self.nationality_risk.get(voice_nat, 0.5)
            face_risk = self.nationality_risk.get(face_nat, 0.5)
            
            # Weight nationality risks
            nationality_score = (voice_risk * 0.5) + (face_risk * 0.5)
            score += nationality_score * 0.3
        
        # Ensure score is between 0 and 1
        score = max(0, min(1, score))
        
        # Determine threat level
        threat_level = 'low'
        for level, (min_score, max_score) in self.threat_levels.items():
            if min_score <= score < max_score:
                threat_level = level
        
        if score >= self.threat_levels['high'][0]:
            threat_level = 'high'
        
        # Create result
        result = {
            'score': score,
            'level': threat_level,
            'factors': {
                'aadhaar_verified': aadhaar_verified,
                'voice_match': voice_match,
                'face_match': face_match,
                'voice_nationality': voice_nat,
                'face_nationality': face_nat,
                'watchlist_match': watchlist_match
            }
        }
        
        return result
    
    def log_threat_assessment(self, subject_name, aadhaar_id, voice_nationality, face_nationality, 
                             threat_score, threat_level, watchlist_match, notes=""):
        """
        Log a threat assessment to the database
        
        Args:
            subject_name (str): Name of the subject
            aadhaar_id (str): Aadhaar ID or "Unknown"
            voice_nationality (str): Predicted nationality from voice
            face_nationality (str): Predicted nationality from face
            threat_score (float): Calculated threat score
            threat_level (str): Threat level (low, medium, high)
            watchlist_match (bool): Whether subject matches watchlist
            notes (str): Additional notes
            
        Returns:
            int: Log ID
        """
        return self.db.log_threat(
            subject_name, aadhaar_id, voice_nationality, face_nationality,
            threat_score, threat_level, watchlist_match, notes
        )