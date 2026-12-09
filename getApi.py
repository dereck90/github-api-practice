import requests

response = requests.get("https://api.github.com/users/dereck90")

if response.status_code == 200:
    data = response.json()
    print(data.get("login"))
else:
    print(f"Error code: {response.status_code}. Try again with another URL")