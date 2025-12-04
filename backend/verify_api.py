
import requests
import time

def verify_api():
    url = "http://localhost:8000/api/navigation/locations"
    print(f"Checking {url}...")
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            print(f"Success! Found {len(data)} locations.")
            for loc in data[:3]: # Show first 3
                print(f"- {loc['name']}")
        else:
            print(f"Failed with status code: {response.status_code}")
            print(response.text)
    except Exception as e:
        print(f"Error connecting to API: {e}")

if __name__ == "__main__":
    time.sleep(2) # Give server a moment to settle
    verify_api()
