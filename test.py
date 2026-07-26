import requests

url = "http://127.0.0.1:8000/proration"

data = {
    "old_price": 49,
    "new_price": 79,
    "days_remaining": 20,
    "days_in_actual_month": 29,
    "spec": "v2"
}

response = requests.post(url, json=data)

print(response.status_code)
print(response.json())