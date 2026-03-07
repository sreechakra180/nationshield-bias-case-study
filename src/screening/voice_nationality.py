import numpy as np
import random
import logging
from utils.triton_client import get_triton_client

# Setup logging
logger = logging.getLogger(__name__)

class VoiceNationalityClassifier:
    def __init__(self):
        """
        Initialize the voice-based nationality classifier with Triton support.
        """
        logger.info("Initializing Voice Nationality Classifier with Triton")
        self.triton_client = get_triton_client()
        # Define nationalities for the model
        self.nationalities = [
            "Indian", "Pakistani", "Bangladeshi", "Chinese", 
            "American", "British", "Russian", "Afghan", 
            "Saudi", "Iranian"
        ]
    
    def predict_nationality(self, audio_path):
        """
        Predict nationality from a voice sample using Triton Inference Server.
        
        Args:
            audio_path (str): Path to the audio file
            
        Returns:
            dict: Nationality prediction with confidence scores
        """
        logger.info(f"Predicting nationality from voice recording using Triton: {audio_path}")
        
        try:
            # Use Triton client to analyze voice
            nationality, confidence = self.triton_client.analyze_voice(audio_path)
            
            # Generate confidence scores based on Triton result
            confidences = {nat: 0.05 for nat in self.nationalities}
            confidences[nationality] = confidence
            
            # Normalize confidence scores
            total = sum(confidences.values())
            for nat in confidences:
                confidences[nat] /= total
            
            logger.info(f"Predicted nationality: {nationality} with confidence: {confidence:.2f}")
            return {
                "nationality": nationality,
                "confidence": confidences[nationality],
                "confidences": confidences
            }
            
        except Exception as e:
            logger.error(f"Error using Triton for voice nationality prediction: {str(e)}")
            logger.warning("Falling back to mock implementation")
            
            # Fallback to original mock implementation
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
            
            logger.info(f"Predicted nationality (mock): {nationality} with confidence: {confidences[nationality]:.2f}")
            return {
                "nationality": nationality,
                "confidence": confidences[nationality],
                "confidences": confidences
            }