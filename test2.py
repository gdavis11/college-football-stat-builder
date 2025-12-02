import requests
import pandas as pd

url = "https://site.web.api.espn.com/apis/common/v3/sports/football/college-football/statistics?stat=team.total&season=2024"
data = requests.get(url).json()

records = data["splits"]["categories"][0]["statistics"]
df = pd.DataFrame(records)
print(df.head())