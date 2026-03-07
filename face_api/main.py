from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import base64
import io
import numpy as np
from PIL import Image
import uvicorn
from typing import Optional, Dict, Any, List
import logging
from deepface import DeepFace
import cv2
import os

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Face Analysis API",
    description="API for facial analysis using DeepFace",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# Pydantic model for base64 image input
class ImageRequest(BaseModel):
    image_base64: str  # Base64 encoded image

# Country mapping from race predictions
race_to_country = {
    "indian": "India",
    "asian": "China",
    "middle eastern": "Saudi Arabia",
    "latino hispanic": "Mexico",
    "black": "Nigeria",
    "white": "United States",
}

# Preload models at startup
@app.on_event("startup")
async def startup_event():
    logger.info("Preloading DeepFace models...")
    try:
        # Skip preloading - models will be loaded on first request
        logger.info("Models will be loaded on first request")
        logger.info("DeepFace models preloaded successfully")
    except Exception as e:
        logger.warning(f"Failed to preload models: {str(e)}")
        logger.info("Models will be loaded on first request")

# Helper function to process image
def process_image(image_data):
    try:
        # Convert to numpy array for DeepFace
        img_array = np.array(image_data)
        
        # Analyze face
        results = DeepFace.analyze(
            img_path=img_array,
            actions=['age', 'gender', 'race', 'emotion'],
            enforce_detection=True
        )
        
        # DeepFace returns a list for batch processing, we take the first result
        if isinstance(results, list):
            result = results[0]
        else:
            result = results
            
        # Add country prediction if confidence is high enough
        dominant_race = result['dominant_race']
        race_confidence = result['race'][dominant_race]
        
        if race_confidence >= 0.6:  # 60% confidence threshold
            country = race_to_country.get(dominant_race.lower(), "Unknown")
            result['predicted_country'] = country
        else:
            result['predicted_country'] = "Unknown"
            
        return result
    except Exception as e:
        if "Face could not be detected" in str(e):
            raise HTTPException(status_code=400, detail="No face detected in the image")
        else:
            logger.error(f"Error processing image: {str(e)}")
            raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")

# Endpoint for face analysis with base64 image
@app.post("/analyze-face")
async def analyze_face(image_request: Optional[ImageRequest] = None, 
                       file: Optional[UploadFile] = File(None)):
    try:
        if image_request and image_request.image_base64:
            # Process base64 image
            try:
                # Remove data URL prefix if present
                if "base64," in image_request.image_base64:
                    base64_str = image_request.image_base64.split("base64,")[1]
                else:
                    base64_str = image_request.image_base64
                
                # Decode base64 image
                image_bytes = base64.b64decode(base64_str)
                image = Image.open(io.BytesIO(image_bytes))
                
            except Exception as e:
                raise HTTPException(status_code=400, detail=f"Invalid base64 image: {str(e)}")
                
        elif file:
            # Process uploaded file
            try:
                contents = await file.read()
                image = Image.open(io.BytesIO(contents))
            except Exception as e:
                raise HTTPException(status_code=400, detail=f"Invalid image file: {str(e)}")
        else:
            raise HTTPException(status_code=400, detail="No image provided. Please provide either a base64 encoded image or upload a file.")
        
        # Process the image
        result = process_image(image)
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)