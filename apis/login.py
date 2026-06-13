import requests

BASE_URL = "https://thinking-tester-contact-list.herokuapp.com"

credentials = {
    "email": "jp@gmail.com",
    "password": "12345678"
}

try:
    res = requests.post(f"{BASE_URL}/users/login", json=credentials)
    res.raise_for_status()
    data = res.json()

    token = data["token"]

    print("=== Login Usuario ===")
    print(f"Status: {res.status_code}")
    print(f"Nombre: {data['user']['firstName']} {data['user']['lastName']}")
    print(f"Email:  {data['user']['email']}")
    print(f"Token:  {token}")

except requests.HTTPError as e:
    print(f"Error HTTP {res.status_code}: {res.text}")
except Exception as e:
    print(f"Error: {e}")
