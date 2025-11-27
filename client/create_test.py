import requests

endpoint = "http://localhost:8000/api/?version=1&from=create_test"

#data = {"name":"test","type":"data"}
json = {"name":"test","type":"json"}

#response = requests.post(endpoint,data=data)
wait_for2 = "none"
json['wait_for'] = wait_for2
response2 = requests.post(endpoint,json=json)
wait_for3 = "all"
json['wait_for'] = wait_for3
response3 = requests.get(endpoint,json=json)

print("response 2")
print(response2.status_code)
print(response2.json())

print("response 3 :")
print(response3.status_code)
print(response3.json())

