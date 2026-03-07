import requests
import json

# Test the API with direct request
url = "http://127.0.0.1:8000/analyze-face"

# Test with form data upload
print("Testing API with form data...")
try:
    # Test with invalid data to verify error handling
    response = requests.post(url, data={"invalid": "data"})
    print(f"Status Code: {response.status_code}")
    print("Response:")
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"Error: {e}")