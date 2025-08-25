import requests

def test_mistral_key():
    api_key = "az7OtQdvdqEuJt3XNaopnLnT7jOfAkbQ"
    url = "https://api.mistral.ai/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    data = {
        "model": "mistral-tiny",
        "messages": [{"role": "user", "content": "Hello!"}],
        "temperature": 0.7
    }
    
    try:
        print("Sending test request to Mistral API...")
        response = requests.post(url, headers=headers, json=data, timeout=10)
        print(f"Status Code: {response.status_code}")
        print("Response:", response.text)
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    test_mistral_key()
