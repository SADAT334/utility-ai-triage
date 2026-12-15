import requests

url = "http://localhost:5678/webhook/utility-triage"
payload = {
    "company": "Sadat Energy & Versorgung GmbH",
    "customer_id": "CUST-101",
    "meter_number": "1ESY1160458921",
    "utility_type": "Strom",
    "reported_value": 14480.5,
    "message": "Hier ist mein aktueller Zaehlerstand.",
}

response = requests.post(url, json=payload, timeout=15)
print("Status:", response.status_code)
print("Body:", response.text)