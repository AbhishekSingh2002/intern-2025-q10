import requests
import json

def test_mistral_connection():
    api_key = "az7OtQdvdqEuJt3XNaopnLnT7jOfAkbQ"
    url = "https://api.mistral.ai/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    data = {
        "model": "mistral-small-latest",
        "messages": [{"role": "user", "content": "Hello!"}],
        "temperature": 0.7
    }
    
    try:
        print("Sending test request to Mistral API...")
        response = requests.post(url, headers=headers, json=data, timeout=10)
        
        print(f"\nStatus Code: {response.status_code}")
        
        if response.status_code == 200:
            print("✅ Success! API connection is working.")
            print("\nResponse:")
            print(json.dumps(response.json(), indent=2))
        else:
            print(f"❌ Error: {response.status_code}")
            print("Response content:", response.text)
            
    except requests.exceptions.RequestException as e:
        print(f"\n❌ Request failed: {e}")
        print("\nTroubleshooting steps:")
        print("1. Check your internet connection")
        print("2. Try using a VPN (some networks block API connections)")
        print("3. Verify the API key is correct and has proper permissions")
        print("4. Check if https://api.mistral.ai is accessible from your network")

if __name__ == "__main__":
    test_mistral_connection()
