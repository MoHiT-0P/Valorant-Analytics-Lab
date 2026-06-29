import requests

url = "https://www.vlr.gg/event/2765/valorant-masters-london-2026"

response = requests.get(url)

with open("data/raw/tournament_page.html", "w", encoding="utf-8") as file:
    file.write(response.text)

print("HTML saved successfully!")