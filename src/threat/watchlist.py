import numpy as np
import pandas as pd
import os
import random
from data.db import Database

class WatchlistManager:
    """Watchlist integration for threat detection (mock version)"""
    
    def __init__(self, db=None):
        """Initialize the watchlist manager with optional database instance"""
        self.db = db if db else Database()
        self.similarity_threshold = 0.65  # Threshold for watchlist matching
        
        # Load watchlist from database
        self.watchlist = self.load_watchlist()
        print("Watchlist manager initialized (MOCK VERSION)")
    
    def load_watchlist(self):
        """Load watchlist from database"""
        watchlist = self.db.get_watchlist()
        
        if not watchlist:
            # Create mock watchlist if empty
            watchlist = self._create_mock_watchlist()
            
            # Save mock watchlist to database
            for entry in watchlist:
                self.db.add_to_watchlist(
                    entry['name'],
                    entry['nationality'],
                    entry['threat_level'],
                    "mock_face_path",
                    "mock_voice_path",
                    entry['face_embedding'].tolist(),
                    entry['voice_embedding'].tolist()
                )
            
            # Reload watchlist from database
            watchlist = self.db.get_watchlist()
        
        return watchlist
    
    def _create_mock_watchlist(self):
        """Create mock watchlist data"""
        watchlist = []
        
        # High threat individuals
        watchlist.append({
            'name': 'Abdul Khan',
            'nationality': 'Pakistani',
            'threat_level': 'high',
            'face_embedding': np.random.rand(128),
            'voice_embedding': np.random.rand(192)
        })
        
        watchlist.append({
            'name': 'Zhang Wei',
            'nationality': 'Chinese',
            'threat_level': 'high',
            'face_embedding': np.random.rand(128),
            'voice_embedding': np.random.rand(192)
        })
        
        # Medium threat individuals
        watchlist.append({
            'name': 'Mikhail Petrov',
            'nationality': 'Russian',
            'threat_level': 'medium',
            'face_embedding': np.random.rand(128),
            'voice_embedding': np.random.rand(192)
        })
        
        return watchlist
    
    def import_from_csv(self, csv_path):
        """Import watchlist from CSV file"""
        try:
            # Check if file exists
            if not os.path.exists(csv_path):
                print(f"CSV file not found: {csv_path}")
                return 0
                
            # Load CSV
            watchlist_df = pd.read_csv(csv_path)
            
            # Validate columns
            required_columns = ['name', 'nationality', 'threat_level']
            for col in required_columns:
                if col not in watchlist_df.columns:
                    raise ValueError(f"Missing required column: {col}")
            
            # Import entries
            count = 0
            for _, row in watchlist_df.iterrows():
                # Generate mock embeddings
                face_embedding = np.random.rand(128)
                voice_embedding = np.random.rand(192)
                
                # Add to database
                self.db.add_to_watchlist(
                    row['name'],
                    row['nationality'],
                    row['threat_level'],
                    "mock_face_path",
                    "mock_voice_path",
                    face_embedding.tolist(),
                    voice_embedding.tolist()
                )
                count += 1
            
            # Reload watchlist
            self.watchlist = self.load_watchlist()
            return count
        
        except Exception as e:
            print(f"Error importing watchlist: {e}")
            return 0
    
    def check_watchlist_match(self, face_path=None, voice_path=None):
        """Check if a face or voice matches anyone on the watchlist"""
        # For the mock implementation, randomly decide if there's a match
        if random.random() < 0.3:  # 30% chance of a match
            # Pick a random entry
            entry = random.choice(self.watchlist)
            match_type = 'face' if face_path else 'voice'
            similarity = random.uniform(self.similarity_threshold, 0.95)
            
            match_details = {
                'name': entry['name'],
                'nationality': entry['nationality'],
                'threat_level': entry['threat_level'],
                'similarity': similarity,
                'match_type': match_type
            }
            return True, match_details
        
        return False, None