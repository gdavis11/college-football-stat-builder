import requests
import utils


ids = utils.load_ids()

#print(ids[15]["id"])

#Using Ole Miss (id = 145) as the benchmark
url = f"https://site.web.api.espn.com/apis/site/v2/sports/football/college-football/teams/{ids[15]["id"]}/statistics"

response = requests.get(url)
data = response.json()

#print(data.keys())     # show top-level fields
#print(f"{data["results"]["stats"]["categories"][0]["stats"][5]["displayName"]}: {data["results"]["stats"]["categories"][0]["stats"][5]["value"]}")



# PASSING

completion_perc_name = data["results"]["stats"]["categories"][0]["stats"][0]["displayName"]
completion_perc = data["results"]["stats"]["categories"][0]["stats"][0]["value"]
print(f"{completion_perc_name}: {completion_perc}")

completions_name = data["results"]["stats"]["categories"][0]["stats"][1]["displayName"]
completions = data["results"]["stats"]["categories"][0]["stats"][1]["value"]
print(f"{completions_name}: {completions}")

interception_perc_name = data["results"]["stats"]["categories"][0]["stats"][2]["displayName"]
interception_perc = data["results"]["stats"]["categories"][0]["stats"][2]["value"]
print(f"{interception_perc_name}: {interception_perc}")

interceptions_name = data["results"]["stats"]["categories"][0]["stats"][3]["displayName"]
interceptions = data["results"]["stats"]["categories"][0]["stats"][3]["value"]
print(f"{interceptions_name}: {interceptions}")

longest_pass_name = data["results"]["stats"]["categories"][0]["stats"][4]["displayName"]
longest_pass = data["results"]["stats"]["categories"][0]["stats"][4]["value"]
print(f"{longest_pass_name}: {longest_pass}")

net_pass_yards_name = data["results"]["stats"]["categories"][0]["stats"][5]["displayName"]
net_pass_yards = data["results"]["stats"]["categories"][0]["stats"][5]["value"]
print(f"{net_pass_yards_name}: {net_pass_yards}")

avg_net_pass_yards_name = data["results"]["stats"]["categories"][0]["stats"][6]["displayName"]
avg_net_pass_yards = data["results"]["stats"]["categories"][0]["stats"][6]["value"]
print(f"{avg_net_pass_yards_name}: {avg_net_pass_yards}")

pass_attempts_name = data["results"]["stats"]["categories"][0]["stats"][7]["displayName"]
pass_attempts = data["results"]["stats"]["categories"][0]["stats"][7]["value"]
print(f"{pass_attempts_name}: {pass_attempts}")

passing_td_perc_name = data["results"]["stats"]["categories"][0]["stats"][8]["displayName"]
passing_td_perc = data["results"]["stats"]["categories"][0]["stats"][8]["value"]
print(f"{passing_td_perc_name}: {passing_td_perc}")

passing_tds_name = data["results"]["stats"]["categories"][0]["stats"][9]["displayName"]
passing_tds = data["results"]["stats"]["categories"][0]["stats"][9]["value"]
print(f"{passing_tds_name}: {passing_tds}")

qb_rating_name = data["results"]["stats"]["categories"][0]["stats"][10]["displayName"]
qb_rating = data["results"]["stats"]["categories"][0]["stats"][10]["value"]
print(f"{qb_rating_name}: {qb_rating}")

sacks_name = data["results"]["stats"]["categories"][0]["stats"][11]["displayName"]
sacks = data["results"]["stats"]["categories"][0]["stats"][11]["value"]
print(f"{sacks_name}: {sacks}")

sack_yds_lost_name = data["results"]["stats"]["categories"][0]["stats"][12]["displayName"]
sack_yds_lost = data["results"]["stats"]["categories"][0]["stats"][12]["value"]
print(f"{sack_yds_lost_name}: {sack_yds_lost}")

passing_yds_per_attempt_name = data["results"]["stats"]["categories"][0]["stats"][13]["displayName"]
passing_yds_per_attempt = data["results"]["stats"]["categories"][0]["stats"][13]["value"]
print(f"{passing_yds_per_attempt_name}: {passing_yds_per_attempt}")

passing_yds_name = data["results"]["stats"]["categories"][0]["stats"][14]["displayName"]
passing_yds = data["results"]["stats"]["categories"][0]["stats"][14]["value"]
print(f"{passing_yds_name}: {passing_yds}")

lost_pass_fumbles_name = data["results"]["stats"]["categories"][0]["stats"][15]["displayName"]
lost_pass_fumbles = data["results"]["stats"]["categories"][0]["stats"][15]["value"]
print(f"{lost_pass_fumbles_name}: {lost_pass_fumbles}")

games_played_name = data["results"]["stats"]["categories"][0]["stats"][16]["displayName"]
games_played = data["results"]["stats"]["categories"][0]["stats"][16]["value"]
print(f"{games_played_name}: {games_played}")

avg_total_yds_name = data["results"]["stats"]["categories"][0]["stats"][17]["displayName"]
avg_total_yds = data["results"]["stats"]["categories"][0]["stats"][17]["value"]
print(f"{avg_total_yds_name}: {avg_total_yds}")

avg_total_pts_name = data["results"]["stats"]["categories"][0]["stats"][18]["displayName"]
avg_total_pts = data["results"]["stats"]["categories"][0]["stats"][18]["value"]
print(f"{avg_total_pts_name}: {avg_total_pts}")

total_pts_name = data["results"]["stats"]["categories"][0]["stats"][19]["displayName"]
total_pts = data["results"]["stats"]["categories"][0]["stats"][19]["value"]
print(f"{total_pts_name}: {total_pts}")

total_tds_name = data["results"]["stats"]["categories"][0]["stats"][20]["displayName"]
total_tds = data["results"]["stats"]["categories"][0]["stats"][20]["value"]
print(f"{total_tds_name}: {total_tds}")

avg_passing_yds_name = data["results"]["stats"]["categories"][0]["stats"][21]["displayName"]
avg_passing_yds = data["results"]["stats"]["categories"][0]["stats"][21]["value"]
print(f"{avg_passing_yds_name}: {avg_passing_yds}")





