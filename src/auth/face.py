import numpy as np
import os
import random
from data.db import Database

class FaceRecognizer:
    """Mock facial recognition system without face_recognition dependency"""
    
    def __init__(self):
        self.db = Database()
        self.similarity_threshold = 0.6  # Threshold for face matching
        print("Face recognition system initialized (MOCK VERSION)")
    
    def extract_embedding(self, image_path):
        """
        Extract face embedding from image file
        
        Args:
            image_path (str): Path to image file
            
        Returns:
            numpy.ndarray: Face embedding vector or None if no face detected
        """
        try:
            # Check if file exists
            if not os.path.exists(image_path):
                print(f"Image file not found: {image_path}")
                return None
            
            # Generate a random embedding vector (128-dimensional)
            embedding = np.random.rand(128)
            # Normalize the embedding
            embedding = embedding / np.linalg.norm(embedding)
            return embedding
            
        except Exception as e:
            print(f"Error extracting face embedding: {e}")
            return None
    
    def compare_embeddings(self, embedding1, embedding2):
        """
        Compare two face embeddings using cosine similarity
        
        Args:
            embedding1 (numpy.ndarray): First face embedding
            embedding2 (numpy.ndarray): Second face embedding
            
        Returns:
            float: Similarity score (0-1)
        """
        if embedding1 is None or embedding2 is None:
            return 0.0
            
        # Calculate cosine similarity
        similarity = np.dot(embedding1, embedding2) / (np.linalg.norm(embedding1) * np.linalg.norm(embedding2))
        
        # Normalize to 0.0-1.0 range
        similarity = (similarity + 1) / 2
        
        return similarity
    
    def verify_face(self, image_path, user_id=None):
        """
        Verify a face against stored samples
        
        Args:
            image_path (str): Path to image file
            user_id (int, optional): User ID to verify against. If None, check all users.
            
        Returns:
            tuple: (is_match, user_id, similarity_score)
        """
        # For demo purposes, return a mock result
        # In a real implementation, we would extract and compare embeddings
        
        # Randomly decide if it's a match (70% chance of match for demo)
        is_match = random.random() < 0.7
        
        # If it's a match, return a high similarity score
        if is_match:
            similarity = random.uniform(self.similarity_threshold, 0.95)
            # Get a random user ID from the database
            users = self.db.get_all_users()
            if users:
                user_id = random.choice(users)['id']
            else:
                user_id = 1  # Default user ID
        else:
            similarity = random.uniform(0.3, self.similarity_threshold - 0.01)
            user_id = None
        
        return is_match, user_id, similarity
    
    def save_face_sample(self, user_id, image_path):
        """
        Save a face sample for a user
        
        Args:
            user_id (int): User ID
            image_path (str): Path to image file
            
        Returns:
            int: Sample ID or None if no face detected
        """
        embedding = self.extract_embedding(image_path)
        
        if embedding is None:
            return None
        
        sample_id = self.db.save_face_sample(user_id, image_path, embedding.tolist())
        return sample_id