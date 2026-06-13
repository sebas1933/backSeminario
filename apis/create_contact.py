import requests

BASE_URL = "https://thinking-tester-contact-list.herokuapp.com"

# 1. Login para obtener el token
credentials = {
    "email": "jp@gmail.com",
    "password": "12345678"
}

try:
    login_res = requests.post(f"{BASE_URL}/users/login", json=credentials)
    login_res.raise_for_status()
    token = login_res.json()["token"]

    print("=== Login exitoso ===")
    print(f"Token: {token}\n")

    # 2. Crear contacto usando el Bearer token
    headers = {"Authorization": f"Bearer {token}"}
    contact_payload = {
        "firstName": "JARR",
        "lastName": "RAMIRE"
    }

    contact_res = requests.post(f"{BASE_URL}/contacts", json=contact_payload, headers=headers)
    contact_res.raise_for_status()
    contact = contact_res.json()

    print("=== Contacto Creado ===")
    print(f"Status: {contact_res.status_code}")
    print(f"ID:     {contact['_id']}")
    print(f"Nombre: {contact['firstName']} {contact['lastName']}")

except requests.HTTPError as e:
    res = e.response
    print(f"Error HTTP {res.status_code}: {res.text}")
except Exception as e:
    print(f"Error: {e}")
