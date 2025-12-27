import requests

# تست با یه سایت دیگه
response = requests.get("https://httpbin.org/ip")
print(f"Your IP: {response.json()}")