import requests
#import utils
import list_of_teams
import list_of_stats

#user_input = "pass7"

def print_selected_stats(user_input):  #Set parameter to user_input

    #for stat in stats:  Will have to load data from list_of_stats as a list (stats) of lists (stat)  --  Put this inside "for team in teams"?
        #if user_input = stat[0]:
            #selected_stat_name = stat[1]
            #selected_stat_value = stat[2]
            #print(f"{team[0]}: {selected_stat_value}")
    # ^^ Will have to put this inside "for team in teams"  (without selected_stat_name)
    
    #for stat in stats:
        #if user_input = stat[0]:
            #print(f"Teams Ranked by {stat[1]}:")

    #ids = utils.load_ids()
    teams = list_of_teams.teams
    stats = list_of_stats.stats

    teams_data = []
    
    for stat in stats:
        if user_input == stat[0]:
            stat_name_url = f"https://site.web.api.espn.com/apis/site/v2/sports/football/college-football/teams/145/statistics"  #Ole Miss id=145 as benchmark
            stat_name_response = requests.get(stat_name_url)
            stat_name_data = stat_name_response.json()
            selected_stat_name = stat_name_data["results"]["stats"]["categories"][stat[1]]["stats"][stat[2]]["displayName"]
            print(f"Teams Ranked by {selected_stat_name}")

    for team in teams:
        url = f"https://site.web.api.espn.com/apis/site/v2/sports/football/college-football/teams/{team[1]}/statistics"

        response = requests.get(url)
        data = response.json()

        for stat in stats:
            if user_input == stat[0]:
                #selected_stat_name = data["results"]["stats"]["categories"][stat[4]]["stats"][stat[6]]["displayName"]
                selected_stat_value = data["results"]["stats"]["categories"][stat[1]]["stats"][stat[2]]["value"]
                #print(f"{team[0]}: {selected_stat_value}")
                teams_data.append({
                    "team": team[0],
                    "value": selected_stat_value
                })

    sorted_teams = sorted(teams_data, key=lambda x: x["value"], reverse = True)
    for rank, t in enumerate(sorted_teams, start=1):
        print(f"{rank}. {t["team"]}: {t["value"]}")


print("=" * 40)
print("TEST TEST TEST\n\n")

#print_selected_stats(user_input)

print("\n\nEND TEST END TEST END TEST")
print("=" * 40)

        

    #print(ids[15]["id"])

    # for id in ids:
    #     url = f"https://site.web.api.espn.com/apis/site/v2/sports/football/college-football/teams/{ids[0]["id"]}/statistics"
    #     response = requests.get(url)
    #     data = response.json()

    #     total_yds_name = data["results"]["stats"]["categories"][1]["stats"][11]["displayName"]
    #     total_yds = data["results"]["stats"]["categories"][1]["stats"][11]["value"]
    #     #print(f"{total_yds_name}: {total_yds}")



# #Using Ole Miss (id = 145) as the benchmark
# url = f"https://site.web.api.espn.com/apis/site/v2/sports/football/college-football/teams/{ids[15]["id"]}/statistics"

# response = requests.get(url)
# data = response.json()

# #print(data.keys())     # show top-level fields
# #print(f"{data["results"]["stats"]["categories"][0]["stats"][5]["displayName"]}: {data["results"]["stats"]["categories"][0]["stats"][5]["value"]}")


# # GENERAL OFFENSIVE STATS
# # data["results"]["stats"]["categories"][0]["stats"]
# # data["results"]["stats"]["categories"][1]["stats"]
# print("\n\nGeneral Offensive Stats:\n")

# games_played_name = data["results"]["stats"]["categories"][0]["stats"][16]["displayName"]
# games_played = data["results"]["stats"]["categories"][0]["stats"][16]["value"]
# print(f"{games_played_name}: {games_played}")

# total_yds_name = data["results"]["stats"]["categories"][1]["stats"][11]["displayName"]
# total_yds = data["results"]["stats"]["categories"][1]["stats"][11]["value"]
# print(f"{total_yds_name}: {total_yds}")

# total_yds_pg_name = data["results"]["stats"]["categories"][0]["stats"][17]["displayName"]
# total_yds_pg = data["results"]["stats"]["categories"][0]["stats"][17]["value"]
# print(f"{total_yds_pg_name}: {total_yds_pg}")

# total_pts_name = data["results"]["stats"]["categories"][0]["stats"][19]["displayName"]
# total_pts = data["results"]["stats"]["categories"][0]["stats"][19]["value"]
# print(f"{total_pts_name}: {total_pts}")

# total_pts_pg_name = data["results"]["stats"]["categories"][0]["stats"][18]["displayName"]
# total_pts_pg = data["results"]["stats"]["categories"][0]["stats"][18]["value"]
# print(f"{total_pts_pg_name}: {total_pts_pg}")

# total_tds_name = data["results"]["stats"]["categories"][0]["stats"][20]["displayName"]
# total_tds = data["results"]["stats"]["categories"][0]["stats"][20]["value"]
# print(f"{total_tds_name}: {total_tds}")

# total_tds_pg_name = "Total Touchdowns Per Game"
# total_tds_pg = round(total_tds/games_played,2)
# print(f"{total_tds_pg_name}: {total_tds_pg}")

# total_offensive_plays_name = data["results"]["stats"]["categories"][1]["stats"][12]["displayName"]
# total_offensive_plays = data["results"]["stats"]["categories"][1]["stats"][12]["value"]
# print(f"{total_offensive_plays_name}: {total_offensive_plays}")



# # PASSING STATS
# # data["results"]["stats"]["categories"][0]["stats"]
# # Stats encapsulate entire season unless otherwise stated: pg = per game
# print("\n\nPassing Stats:\n")

# completion_perc_name = data["results"]["stats"]["categories"][0]["stats"][0]["displayName"]
# completion_perc = data["results"]["stats"]["categories"][0]["stats"][0]["value"]
# print(f"{completion_perc_name}: {completion_perc}")

# completions_name = data["results"]["stats"]["categories"][0]["stats"][1]["displayName"]
# completions = data["results"]["stats"]["categories"][0]["stats"][1]["value"]
# print(f"{completions_name}: {completions}")

# interception_perc_name = data["results"]["stats"]["categories"][0]["stats"][2]["displayName"]
# interception_perc = data["results"]["stats"]["categories"][0]["stats"][2]["value"]
# print(f"{interception_perc_name}: {interception_perc}")

# interceptions_name = data["results"]["stats"]["categories"][0]["stats"][3]["displayName"]
# interceptions = data["results"]["stats"]["categories"][0]["stats"][3]["value"]
# print(f"{interceptions_name}: {interceptions}")

# longest_pass_name = data["results"]["stats"]["categories"][0]["stats"][4]["displayName"]
# longest_pass = data["results"]["stats"]["categories"][0]["stats"][4]["value"]
# print(f"{longest_pass_name}: {longest_pass}")

# net_pass_yards_name = data["results"]["stats"]["categories"][0]["stats"][5]["displayName"]
# net_pass_yards = data["results"]["stats"]["categories"][0]["stats"][5]["value"]
# print(f"{net_pass_yards_name}: {net_pass_yards}")

# net_pass_yards_pg_name = data["results"]["stats"]["categories"][0]["stats"][6]["displayName"]
# net_pass_yards_pg = data["results"]["stats"]["categories"][0]["stats"][6]["value"]
# print(f"{net_pass_yards_pg_name}: {net_pass_yards_pg}")

# pass_attempts_name = data["results"]["stats"]["categories"][0]["stats"][7]["displayName"]
# pass_attempts = data["results"]["stats"]["categories"][0]["stats"][7]["value"]
# print(f"{pass_attempts_name}: {pass_attempts}")

# pass_td_perc_name = data["results"]["stats"]["categories"][0]["stats"][8]["displayName"]
# pass_td_perc = data["results"]["stats"]["categories"][0]["stats"][8]["value"]
# print(f"{pass_td_perc_name}: {pass_td_perc}")

# pass_tds_name = data["results"]["stats"]["categories"][0]["stats"][9]["displayName"]
# pass_tds = data["results"]["stats"]["categories"][0]["stats"][9]["value"]
# print(f"{pass_tds_name}: {pass_tds}")

# qb_rating_name = data["results"]["stats"]["categories"][0]["stats"][10]["displayName"]
# qb_rating = data["results"]["stats"]["categories"][0]["stats"][10]["value"]
# print(f"{qb_rating_name}: {qb_rating}")

# sacks_name = data["results"]["stats"]["categories"][0]["stats"][11]["displayName"]
# sacks = data["results"]["stats"]["categories"][0]["stats"][11]["value"]
# print(f"{sacks_name}: {sacks}")

# sack_yds_lost_name = data["results"]["stats"]["categories"][0]["stats"][12]["displayName"]
# sack_yds_lost = data["results"]["stats"]["categories"][0]["stats"][12]["value"]
# print(f"{sack_yds_lost_name}: {sack_yds_lost}")

# pass_yds_per_attempt_name = data["results"]["stats"]["categories"][0]["stats"][13]["displayName"]
# pass_yds_per_attempt = data["results"]["stats"]["categories"][0]["stats"][13]["value"]
# print(f"{pass_yds_per_attempt_name}: {pass_yds_per_attempt}")

# pass_yds_name = data["results"]["stats"]["categories"][0]["stats"][14]["displayName"]
# pass_yds = data["results"]["stats"]["categories"][0]["stats"][14]["value"]
# print(f"{pass_yds_name}: {pass_yds}")

# lost_pass_fumbles_name = data["results"]["stats"]["categories"][0]["stats"][15]["displayName"]
# lost_pass_fumbles = data["results"]["stats"]["categories"][0]["stats"][15]["value"]
# print(f"{lost_pass_fumbles_name}: {lost_pass_fumbles}")

# pass_yds_pg_name = data["results"]["stats"]["categories"][0]["stats"][21]["displayName"]
# pass_yds_pg = data["results"]["stats"]["categories"][0]["stats"][21]["value"]
# print(f"{pass_yds_pg_name}: {pass_yds_pg}")




# # RUSHING STATS
# # data["results"]["stats"]["categories"][1]["stats"]
# print("\n\nRushing Stats:\n")

# rush_attempts_name = data["results"]["stats"]["categories"][1]["stats"][0]["displayName"]
# rush_attempts = data["results"]["stats"]["categories"][1]["stats"][0]["value"]
# print(f"{rush_attempts_name}: {rush_attempts}")

# rush_yds_name = data["results"]["stats"]["categories"][1]["stats"][1]["displayName"]
# rush_yds = data["results"]["stats"]["categories"][1]["stats"][1]["value"]
# print(f"{rush_yds_name}: {rush_yds}")

# rush_yds_per_attempt_name = data["results"]["stats"]["categories"][1]["stats"][2]["displayName"]
# rush_yds_per_attempt = data["results"]["stats"]["categories"][1]["stats"][2]["value"]
# print(f"{rush_yds_per_attempt_name}: {rush_yds_per_attempt}")

# longest_rush_name = data["results"]["stats"]["categories"][1]["stats"][3]["displayName"]
# longest_rush = data["results"]["stats"]["categories"][1]["stats"][3]["value"]
# print(f"{longest_rush_name}: {longest_rush}")

# #big_rush_plays_name = data["results"]["stats"]["categories"][1]["stats"][4]["displayName"]
# #big_rush_plays = data["results"]["stats"]["categories"][1]["stats"][4]["value"]
# #print(f"{big_rush_plays_name}: {big_rush_plays}")

# rush_tds_name = data["results"]["stats"]["categories"][1]["stats"][5]["displayName"]
# rush_tds = data["results"]["stats"]["categories"][1]["stats"][5]["value"]
# print(f"{rush_tds_name}: {rush_tds}")

# rush_yds_pg_name = data["results"]["stats"]["categories"][1]["stats"][6]["displayName"]
# rush_yds_pg = data["results"]["stats"]["categories"][1]["stats"][6]["value"]
# print(f"{rush_yds_pg_name}: {rush_yds_pg}")

# #rush_fumbles_name = data["results"]["stats"]["categories"][1]["stats"][7]["displayName"]
# #rush_fumbles = data["results"]["stats"]["categories"][1]["stats"][7]["value"]
# #print(f"{rush_fumbles_name}: {rush_fumbles}")

# #rush_fumbles_lost_name = data["results"]["stats"]["categories"][1]["stats"][8]["displayName"]
# #rush_fumbles_lost = data["results"]["stats"]["categories"][1]["stats"][8]["value"]
# #print(f"{rush_fumbles_lost_name}: {rush_fumbles_lost}")

# #rush_first_downs_name = data["results"]["stats"]["categories"][1]["stats"][9]["displayName"]
# #rush_first_downs = data["results"]["stats"]["categories"][1]["stats"][9]["value"]
# #print(f"{rush_first_downs_name}: {rush_first_downs}")

