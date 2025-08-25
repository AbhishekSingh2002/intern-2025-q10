import requests

try:
    print("Testing connection to Mistral API...")
    response = requests.get("https://api.mistral.ai", timeout=10)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text[:200]}...")
except Exception as e:
    print(f"Error: {str(e)}")
    print("\nTroubleshooting steps:")
    print("1. Check your internet connection")
    print("2. Try using a VPN (some networks block API connections)")
    print("3. Run 'ping api.mistral.ai' in your terminal to check connectivity")
