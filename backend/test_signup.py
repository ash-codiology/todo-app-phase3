import requests
import json

def test_signup():
    url = "http://localhost:8000/api/auth/signup" # Corrected URL based on router prefix
    # Based on models.py: UserCreate has email, password, name
    payload = {
        "email": "test_user_v8@example.com",
        "password": "password123",
        "name": "Debug User"
    }
    
    print(f"Sending signup request to {url}...")
    try:
        response = requests.post(url, json=payload)
        print(f"Status Code: {response.status_code}")
        try:
            print(f"Response: {json.dumps(response.json(), indent=2)}")
        except:
            print(f"Response Text: {response.text}")
    except Exception as e:
        print(f"Request failed: {e}")

if __name__ == "__main__":
    test_signup()
