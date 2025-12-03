import requests

url = "https://site.web.api.espn.com/apis/site/v2/sports/football/college-football/teams/333/statistics"

response = requests.get(url)
data = response.json()

#print(data.keys())     # show top-level fields
print(f"{data["results"]["stats"]["categories"][0]["stats"][5]["displayName"]}: {data["results"]["stats"]["categories"][0]["stats"][5]["value"]}")
