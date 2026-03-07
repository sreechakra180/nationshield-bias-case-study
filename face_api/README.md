# Face Analysis API

A FastAPI backend that integrates DeepFace for facial analysis, providing age, gender, race, emotion detection, and country prediction.

## Features

- Face detection and analysis using DeepFace
- Supports both base64 and multipart file uploads
- Analyzes age, gender, race, and emotion
- Predicts likely country based on race
- Includes confidence threshold handling
- CORS-enabled for frontend integration
- Optimized startup with model preloading

## Installation

### Local Setup

1. Clone the repository
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
uvicorn main:app --reload
```

The API will be available at http://localhost:8000

### Docker Deployment

1. Build the Docker image:

```bash
docker build -t face-analysis-api .
```

2. Run the container:

```bash
docker run -p 8000:8000 face-analysis-api
```

## API Usage

### Endpoint

`POST /analyze-face`

### Request Options

#### Option 1: Base64 Image

```json
{
  "image": "base64_encoded_image_string"
}
```

#### Option 2: File Upload

Send a multipart form with a file field named "file".

### Response

```json
{
  "age": 30,
  "gender": "Man",
  "dominant_race": "asian",
  "race": {
    "asian": 0.76,
    "indian": 0.10,
    "black": 0.05,
    "white": 0.04,
    "middle eastern": 0.03,
    "latino hispanic": 0.02
  },
  "dominant_emotion": "neutral",
  "emotion": {
    "neutral": 0.65,
    "happy": 0.12,
    "sad": 0.07,
    "angry": 0.06,
    "surprise": 0.05,
    "fear": 0.03,
    "disgust": 0.02
  },
  "predicted_country": "China"
}
```

## Example Usage

### cURL Example

```bash
# Base64 image
curl -X POST "http://localhost:8000/analyze-face" \
  -H "Content-Type: application/json" \
  -d '{"image": "data:image/jpeg;base64,/9j/4AAQSkZJRgABAQEAYABgAAD/2wBDAAIBAQIBAQICAgICAgICAwUDAwMDAwYEBAMFBwYHBwcGBwcICQsJCAgKCAcHCg0KCgsMDAwMBwkODw0MDgsMDAz/2wBDAQICAgMDAwYDAwYMCAcIDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAz/wAARCAABAAEDASIAAhEBAxEB/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUFBAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEAAwEBAQEBAQEBAQAAAAAAAAECAwQFBgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAECAxEEBSExBhJBUQdhcRMiMoEIFEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElKU1RVVldYWVpjZGVmZ2hpanN0dXZ3eHl6goOEhYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3uLm6wsPExcbHyMnK0tPU1dbX2Nna4uPk5ebn6Onq8vP09fb3+Pn6/9oADAMBAAIRAxEAPwD9/KKKKAP/2Q=="}'

# File upload
curl -X POST "http://localhost:8000/analyze-face" \
  -F "file=@/path/to/your/image.jpg"
```

### Frontend Example (JavaScript)

```javascript
// Using fetch with base64 image
async function analyzeWithBase64() {
  const base64Image = 'data:image/jpeg;base64,...'; // Your base64 image
  
  const response = await fetch('http://localhost:8000/analyze-face', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ image: base64Image }),
  });
  
  const result = await response.json();
  console.log(result);
}

// Using axios with file upload
async function analyzeWithFileUpload() {
  const formData = new FormData();
  const fileInput = document.querySelector('input[type="file"]');
  
  formData.append('file', fileInput.files[0]);
  
  const response = await axios.post('http://localhost:8000/analyze-face', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  
  console.log(response.data);
}
```

## Error Handling

The API returns appropriate HTTP status codes:

- 400: Bad Request (invalid image, no face detected)
- 500: Server Error (processing error)

## Notes

- The country prediction is based on a simple mapping from race to likely countries
- Confidence threshold of 60% is applied for country prediction
- For production use, consider adding authentication and rate limiting