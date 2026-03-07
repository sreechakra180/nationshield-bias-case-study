import numpy as np
import os
import random
from data.db import Database

class VoiceRecognizer:
    def __init__(self, threshold=0.75):
        """
        Initialize the voice recognizer with a similarity threshold.
        
        Args:
            threshold (float): Similarity threshold for voice verification (0.0 to 1.0)
        """
        self.threshold = threshold
        self.db = Database()
        print("Voice recognition system initialized (MOCK VERSION)")
    
    def extract_voice_embedding(self, voice_path):
        """
        Extract voice embedding from an audio file.
        
        Args:
            voice_path (str): Path to the voice audio file
            
        Returns:
            numpy.ndarray: Voice embedding vector
        """
        try:
            # Check if file exists
            if not os.path.exists(voice_path):
                print(f"Voice file not found: {voice_path}")
                return None
            
            # Generate a random embedding vector (128-dimensional)
            embedding = np.random.rand(128)
            # Normalize the embedding
            embedding = embedding / np.linalg.norm(embedding)
            return embedding
        
        except Exception as e:
            print(f"Error extracting voice embedding: {e}")
            return None
    
    def compare_voice_embeddings(self, embedding1, embedding2):
        """
        Compare two voice embeddings and return a similarity score.
        
        Args:
            embedding1 (numpy.ndarray): First voice embedding
            embedding2 (numpy.ndarray): Second voice embedding
            
        Returns:
            float: Similarity score (0.0 to 1.0)
        """
        if embedding1 is None or embedding2 is None:
            return 0.0
        
        # Calculate cosine similarity
        similarity = np.dot(embedding1, embedding2) / (np.linalg.norm(embedding1) * np.linalg.norm(embedding2))
        
        # Normalize to 0.0-1.0 range
        similarity = (similarity + 1) / 2
        
        return similarity
    
    def verify_voice(self, voice_path, user_id=None):
        """
        Verify a voice sample against stored samples.
        
        Args:
            voice_path (str): Path to the voice audio file
            user_id (str, optional): User ID to verify against. If None, check against all users.
            
        Returns:
            tuple: (is_match, user_id, similarity)
        """
        # For demo purposes, return a mock result
        # In a real implementation, we would extract and compare embeddings
        
        # Randomly decide if it's a match (70% chance of match for demo)
        is_match = random.random() < 0.7
        
        # If it's a match, return a high similarity score
        if is_match:
            similarity = random.uniform(self.threshold, 0.95)
            # Get a random user ID from the database
            users = self.db.get_all_users()
            if users:
                user_id = random.choice(users)['id']
            else:
                user_id = "user_001"
        else:
            similarity = random.uniform(0.3, self.threshold - 0.01)
            user_id = None
        
        return is_match, user_id, similarity
    
    def save_voice_sample(self, voice_path, user_id):
        """
        Save a voice sample to the database.
        
        Args:
            voice_path (str): Path to the voice audio file
            user_id (str): User ID to associate with the voice sample
            
        Returns:
            bool: True if successful, False otherwise
        """
        # Extract embedding from the voice sample
        embedding = self.extract_voice_embedding(voice_path)
        
        if embedding is None:
            return False
        
        # Save the embedding to the database
        return self.db.add_voice_sample(user_id, embedding.tolist())