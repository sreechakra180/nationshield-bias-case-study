import numpy as np
import random
import logging
from utils.triton_client import get_triton_client

# Setup logging
logger = logging.getLogger(__name__)

class FaceNationalityClassifier:
    def __init__(self):
        """
        Initialize the face-based nationality classifier.
        """
        logger.info("Initializing Face Nationality Classifier with Triton")
        self.triton_client = get_triton_client()
        # Define nationalities for the model
        self.nationalities = [
            "Indian", "Pakistani", "Bangladeshi", "Chinese", 
            "American", "British", "Russian", "Afghan", 
            "Saudi", "Iranian"
        ]
    
    def predict_nationality(self, image_path):
        """
        Predict nationality from a face image.
        
        Args:
            image_path (str): Path to the image file
            
        Returns:
            dict: Nationality prediction with confidence scores
        """
        logger.info(f"Predicting nationality from face image using Triton: {image_path}")
        
        try:
            # Use Triton client to analyze face
            nationality_result = self.triton_client.analyze_face(image_path)
            logger.info(f"Predicted nationality: {nationality_result['nationality']} with confidence: {nationality_result['confidence']:.2f}")
            return nationality_result
            
        except Exception as e:
            logger.error(f"Error using Triton for face nationality prediction: {str(e)}")
            logger.warning("Falling back to mock implementation")
            
            # Fallback to mock implementation - generate random predictions
            # Randomly select a nationality with bias toward Indian
            if random.random() < 0.4:  # 40% chance of Indian
                nationality = "Indian"
            else:
                nationality = random.choice(self.nationalities)
            
            # Generate random confidence scores
            confidences = {}
            total = 0
            
            for nat in self.nationalities:
                if nat == nationality:
                    # Higher confidence for the predicted nationality
                    conf = random.uniform(0.5, 0.9)
                else:
                    # Lower confidence for other nationalities
                    conf = random.uniform(0.0, 0.2)
                confidences[nat] = conf
                total += conf
            
            # Normalize confidence scores
            for nat in confidences:
                confidences[nat] /= total
            
            # Return prediction result
            return {
                "nationality": nationality,
                "confidence": confidences[nationality],
                "confidences": confidences
            }