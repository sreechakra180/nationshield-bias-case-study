import requests
import base64
import os
import json

# API endpoint
url = "http://127.0.0.1:8000/analyze-face"

# Test with a sample image from the mock data directory
sample_image_path = "../data/mock/face_samples/sample1.jpg"

# Check if the sample image exists
if not os.path.exists(sample_image_path):
    print(f"Sample image {sample_image_path} not found.")
    print("Looking for any image file in the data directory...")
    
    # Try to find any image in the data directory
    for root, dirs, files in os.walk("../data"):
        for file in files:
            if file.endswith(('.jpg', '.jpeg', '.png')):
                sample_image_path = os.path.join(root, file)
                print(f"Found image: {sample_image_path}")
                break
        if os.path.exists(sample_image_path):
            break

# If still no image found, exit
if not os.path.exists(sample_image_path):
    print("No sample images found. Please add an image to test.")
    exit(1)

print(f"Using image: {sample_image_path}")

# Read and encode the image
with open(sample_image_path, "rb") as image_file:
    encoded_image = base64.b64encode(image_file.read()).decode('utf-8')

# Prepare the payload
payload = {
    "image_base64": encoded_image
}

# Send the request
try:
    print("Sending request to API...")
    response = requests.post(url, json=payload)
    
    # Print the response
    print(f"Status Code: {response.status_code}")
    print("Response:")
    print(json.dumps(response.json(), indent=2))
    
except Exception as e:
    print(f"Error: {e}")

# Test error handling with invalid image
print("\nTesting error handling with invalid image...")
try:
    invalid_payload = {
        "image_base64": "invalid_base64_string"
    }
    response = requests.post(url, json=invalid_payload)
    print(f"Status Code: {response.status_code}")
    print("Response:")
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"Error: {e}")