import requests

URL = "http://localhost:5678/webhook/utility-triage"

test_cases = [
    {
        "label": "1. NORMAL (Expected: AUTO_LOG)",
        "payload": {
            "company": "Sadat Energy & Versorgung GmbH",
            "customer_id": "CUST-101",
            "meter_number": "1ESY1160458921",
            "utility_type": "Strom",
            "reported_value": 14480.5,
            "message": "Hier ist mein aktueller Zaehlerstand."
        }
    },
    {
        "label": "2. ANOMALY (Expected: HUMAN_REVIEW)",
        "payload": {
            "company": "Sadat Energy & Versorgung GmbH",
            "customer_id": "CUST-204",
            "meter_number": "2GAS8839201144",
            "utility_type": "Gas",
            "reported_value": 9999.0,
            "message": "Bitte Zaehlerstand verbuchen."
        }
    },
    {
        "label": "3. EMERGENCY (Expected: EMERGENCY)",
        "payload": {
            "company": "Sadat Energy & Versorgung GmbH",
            "customer_id": "CUST-309",
            "meter_number": "2GAS8839201144",
            "utility_type": "Gas",
            "reported_value": 4835.0,
            "message": "Hilfe, es riecht stark nach Gas im Keller!"
        }
    }
]

for case in test_cases:
    print(f"\n--- {case['label']} ---")
    res = requests.post(URL, json=case["payload"], timeout=15)
    print("Status:", res.status_code)
    print("Response:", res.json())
