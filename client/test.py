import requests

endpoint_home = "http://localhost:8000/api/?from=test.py"

response = requests.get(endpoint_home)

print(response.status_code)
print(response.json())