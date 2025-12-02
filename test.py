import requests

team_id = 333  # Alabama
url = f"https://site.web.api.espn.com/apis/site/v2/sports/football/college-football/teams/{team_id}?enable=statistics"

data = requests.get(url).json()

stats = data["team"]["record"]["items"][0]["stats"][2]["value"]
print(stats)
