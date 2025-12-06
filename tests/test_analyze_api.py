import requests
import json

BASE_URL = "http://127.0.0.1:5000"
LOGIN_URL = f"{BASE_URL}/auth/login"
ANALYZE_URL = f"{BASE_URL}/crawler_mgmt/api/analyze"

def test_analyze():
    session = requests.Session()
    
    # 1. Login
    print("Logging in...")
    resp = session.post(LOGIN_URL, data={"username": "admin", "password": "admin123"}, allow_redirects=False)
    # Flask-Login usually redirects on success, or returns 200 if it's an API. 
    # Let's check the response.
    if resp.status_code == 302:
        print("Login redirect (success)")
    elif resp.status_code == 200:
        print("Login success")
    else:
        print(f"Login failed: {resp.status_code}")
        return

    # 2. Analyze
    print("Testing Analyze API...")
    payload = {
        "url": "https://www.baidu.com/s?wd=test&pn=10",
        "headers": ""
    }
    resp = session.post(ANALYZE_URL, json=payload)
    print(f"Analyze Status: {resp.status_code}")
    print(f"Analyze Response: {resp.text}")
    
    try:
        data = resp.json()
        if data['code'] == 0:
            print("Analyze Success!")
            print(f"Base URL: {data['data']['base_url']}")
            print(f"Pagination: {data['data']['pagination']}")
        else:
            print(f"Analyze Failed: {data['msg']}")
    except Exception as e:
        print(f"Error parsing response: {e}")

if __name__ == "__main__":
    test_analyze()
