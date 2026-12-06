import requests

resp = requests.get("https://api.ipify.org?format=json")
print(resp.json())

"""
resp = requests.get("http://localhost:8000/api/profile")
print(resp.json())
"""