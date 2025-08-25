import requests
import sys

def test_connection():
    url = "https://api.mistral.ai/v1/models"
    api_key = "az7OtQdvdqEuJt3XNaopnLnT7jOfAkbQ"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    try:
        print("Attempting to connect to Mistral API...")
        response = requests.get(url, headers=headers, timeout=10)
        print(f"Status Code: {response.status_code}")
        print("Response:", response.text[:500])
    except Exception as e:
        print(f"Error: {str(e)}")
        print("\nTroubleshooting steps:")
        print("1. Check your internet connection")
        print("2. Try using a VPN (some networks block API connections)")
        print("3. Verify the API key is correct")

if __name__ == "__main__":
    test_connection()
