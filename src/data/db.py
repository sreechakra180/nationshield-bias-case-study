import sqlite3
import json
import numpy as np
from datetime import datetime

class Database:
    def __init__(self, db_path='../../data/db/nationshield.db'):
        self.db_path = db_path
        
    def get_connection(self):
        return sqlite3.connect(self.db_path)
    
    def verify_aadhaar(self, aadhaar_id):
        """Mock Aadhaar verification"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE aadhaar_id = ?", (aadhaar_id,))
        user = cursor.fetchone()
        conn.close()
        return user is not None, user
    
    def get_user_by_aadhaar(self, aadhaar_id):
        """Get user details by Aadhaar ID"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE aadhaar_id = ?", (aadhaar_id,))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            return {
                'id': user[0],
                'aadhaar_id': user[1],
                'name': user[2],
                'dob': user[3],
                'address': user[4],
                'phone': user[5],
                'is_citizen': user[6]
            }
        return None
    
    def get_voice_samples(self, user_id=None):
        """Get voice samples for a user or all samples"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if user_id:
            cursor.execute("SELECT * FROM voice_samples WHERE user_id = ?", (user_id,))
        else:
            cursor.execute("SELECT * FROM voice_samples")
            
        samples = cursor.fetchall()
        conn.close()
        
        return [{'id': s[0], 'user_id': s[1], 'path': s[2], 'embedding': json.loads(s[3])} 
                for s in samples]
    
    def get_face_samples(self, user_id=None):
        """Get face samples for a user or all samples"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if user_id:
            cursor.execute("SELECT * FROM face_samples WHERE user_id = ?", (user_id,))
        else:
            cursor.execute("SELECT * FROM face_samples")
            
        samples = cursor.fetchall()
        conn.close()
        
        return [{'id': s[0], 'user_id': s[1], 'path': s[2], 'embedding': json.loads(s[3])} 
                for s in samples]
    
    def save_voice_sample(self, user_id, sample_path, embedding):
        """Save a voice sample"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        embedding_json = json.dumps(embedding)
        cursor.execute(
            "INSERT INTO voice_samples (user_id, sample_path, embedding) VALUES (?, ?, ?)",
            (user_id, sample_path, embedding_json)
        )
        
        conn.commit()
        sample_id = cursor.lastrowid
        conn.close()
        
        return sample_id
    
    def save_face_sample(self, user_id, sample_path, embedding):
        """Save a face sample"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        embedding_json = json.dumps(embedding)
        cursor.execute(
            "INSERT INTO face_samples (user_id, sample_path, embedding) VALUES (?, ?, ?)",
            (user_id, sample_path, embedding_json)
        )
        
        conn.commit()
        sample_id = cursor.lastrowid
        conn.close()
        
        return sample_id
    
    def get_watchlist(self):
        """Get all persons in the watchlist"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM watchlist")
        watchlist = cursor.fetchall()
        conn.close()
        
        return [
            {
                'id': w[0],
                'name': w[1],
                'nationality': w[2],
                'threat_level': w[3],
                'face_path': w[4],
                'voice_path': w[5],
                'face_embedding': json.loads(w[6]),
                'voice_embedding': json.loads(w[7])
            }
            for w in watchlist
        ]
    
    def add_to_watchlist(self, name, nationality, threat_level, face_path, voice_path, face_embedding, voice_embedding):
        """Add a person to the watchlist"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        face_embedding_json = json.dumps(face_embedding)
        voice_embedding_json = json.dumps(voice_embedding)
        
        cursor.execute(
            """INSERT INTO watchlist 
               (name, nationality, threat_level, face_path, voice_path, face_embedding, voice_embedding) 
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (name, nationality, threat_level, face_path, voice_path, face_embedding_json, voice_embedding_json)
        )
        
        conn.commit()
        watchlist_id = cursor.lastrowid
        conn.close()
        
        return watchlist_id
    
    def log_threat(self, subject_name, aadhaar_id, nationality_voice, nationality_face, 
                  threat_score, threat_level, watchlist_match, notes=""):
        """Log a threat assessment"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        timestamp = datetime.now().isoformat()
        
        cursor.execute(
            """INSERT INTO threat_logs 
               (timestamp, subject_name, aadhaar_id, nationality_voice, nationality_face, 
                threat_score, threat_level, watchlist_match, notes) 
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (timestamp, subject_name, aadhaar_id, nationality_voice, nationality_face, 
             threat_score, threat_level, watchlist_match, notes)
        )
        
        conn.commit()
        log_id = cursor.lastrowid
        conn.close()
        
        return log_id
    
    def get_threat_logs(self, limit=50):
        """Get recent threat logs"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM threat_logs ORDER BY timestamp DESC LIMIT ?", (limit,))
        logs = cursor.fetchall()
        conn.close()
        
        return [
            {
                'id': log[0],
                'timestamp': log[1],
                'subject_name': log[2],
                'aadhaar_id': log[3],
                'nationality_voice': log[4],
                'nationality_face': log[5],
                'threat_score': log[6],
                'threat_level': log[7],
                'watchlist_match': log[8],
                'notes': log[9]
            }
            for log in logs
        ]