import os
import requests
from dotenv import load_dotenv

def test_mistral_connection():
    load_dotenv()
    api_key = os.getenv("MISTRAL_API_KEY")
    
    if not api_key:
        print("Error: MISTRAL_API_KEY not found in environment variables")
        return
        
    print("Testing connection to Mistral API...")
    
    url = "https://api.mistral.ai/v1/models"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        print(f"Status Code: {response.status_code}")
        print("Response:", response.text[:500])  # Print first 500 chars of response
        
        if response.status_code == 200:
            print("\n✅ Successfully connected to Mistral API!")
            print("Available models:")
            for model in response.json().get('data', [])[:5]:  # Show first 5 models
                print(f"- {model.get('id')}")
        else:
            print(f"\n❌ API returned status code: {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"\n❌ Error connecting to Mistral API: {str(e)}")
        print("\nTroubleshooting steps:")
        print("1. Check your internet connection")
        print("2. Verify your API key is correct")
        print("3. Check if Mistral's API is experiencing issues")

if __name__ == "__main__":
    test_mistral_connection()
