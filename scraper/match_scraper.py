import requests

url = "https://www.vlr.gg/event/2613/valorant-masters-london-2026"

response = requests.get(url)

print(response.status_code)