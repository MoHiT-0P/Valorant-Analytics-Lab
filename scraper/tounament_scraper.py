import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = "https://www.vlr.gg/event/matches/2765/valorant-masters-london-2026/?series_id=all"

# response = requests.get(URL)
# print(f"Status Code: {response.status_code}")

# soup = BeautifulSoup(response.text, "html.parser")
# print(soup.title.text)
# anchors = soup.find_all("a", class_="match-item")

# print(f"Total anchors: {len(anchors)}")
# matches = soup.find_all("a", class_="match-item")

# match = matches[0]


# for i, anchor in enumerate(anchors[:50]):
#     print(f"{i}:")
#     print("Class:", anchor.get("class"))
#     print("Href :", anchor.get("href"))
#     print("-"*40)

# print(match.prettify())

# print(match.find("div",class_="text-of").text)



def parse_match(match):
    '''{
    "team1": "...",
    "team2": "...",
    "score1": "...",
    "score2": "...",
    "time": "...",
    "round": "...",
    "stage": "...",
    "url": "..."
}'''
    BASE_URL = "https://www.vlr.gg"
    match_data = {}
    match_data["team1"] = match.find_all("div", class_="text-of")[0].text.strip()
    match_data["team2"] = match.find_all("div", class_="text-of")[1].text.strip()
    match_data["score1"] = int(match.find_all("div", class_="match-item-vs-team-score")[0].text.strip())
    match_data["score2"] = int(match.find_all("div", class_="match-item-vs-team-score")[1].text.strip())
    match_data["time"] = match.find("div", class_="match-item-time").text.strip()
    match_data["round"] = match.find("div", class_="match-item-event-series text-of").text.strip()
    event = match.find("div", class_="match-item-event text-of")


    match_data["stage"] = list(event.stripped_strings)[1]
    match_data["url"] = BASE_URL + match.get("href")
    return match_data

# for match in matches:
#     print(parse_match(match))

def main():

    response = requests.get(URL)

    soup = BeautifulSoup(response.text, "html.parser")

    matches = soup.find_all("a", class_="match-item")

    all_matches = []

    for match in matches:
        all_matches.append(parse_match(match))

    df = pd.DataFrame(all_matches)

    df.to_csv(
        "data/raw/matches.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print(f"Successfully scraped {len(df)} matches.")

if __name__ == "__main__":
    main()