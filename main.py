import requests
#import csv
#import utils
#import stat_ids
import list_of_teams
import list_of_stats



# def load_team_ids():
#     teams = []
#     with open("team_ids.csv", newline="") as file:
#         reader = csv.DictReader(file)
#         for row in reader:
#             team = {
#                 "team_name": row["team"],
#                 "team_id": row["id"]
#             }
#             teams.append(team)
#     return teams


def assemble_valid_stats():
    valid_stats = []
    for stat in list_of_stats.stats:
        valid_stats.append(stat[0])
    return valid_stats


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
            print(f"\nTeams Ranked by {selected_stat_name}")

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






def main():
    print("Welcome to the College Football Stat Builder!")

    #teams = load_team_ids()
    valid_stats = assemble_valid_stats()

    # teams = load_team_ids()

    # ids = utils.load_ids()

    # url = f"https://site.web.api.espn.com/apis/site/v2/sports/football/college-football/teams/{ids[15]["id"]}/statistics"

    # response = requests.get(url)
    # data = response.json()

    #print(f"{data["results"]["stats"]["categories"][0]["stats"][5]["displayName"]}: {data["results"]["stats"]["categories"][0]["stats"][5]["value"]}")

    
    
    while True:
        print("\n\nWhat stat type would you like to rank teams by?")
        print("1 - General")
        print("2 - Scoring")
        print("3 - Downs")
        print("4 - Passing")
        print("5 - Receiving")
        print("6 - Rushing")
        print("7 - Defensive")
        print("8 - Returning")
        print("9 - Kicking")
        print("10 - Punting")
        print("11 - Fumbles")
        print("q - Quit")

        stat_type_input = input("Enter your choice (1-11 or q): ").strip()

        if stat_type_input == "1":
            print("\nWhat stat would you like to rank teams by?")
            print("gen1 - Games Played")
            print("gen2 - Total Yards")
            print("gen3 - Total Yards Per Game")
            print("gen4 - Total Offensive Plays")
            print("gen5 - Total Penalties Called Against")
            print("gen6 - Total Penalty Yards Lost")
            print("gen7 - Possession Time in Seconds")
            print("gen8 - Total Takeaways")
            print("gen9 - Total Giveaways")
            print("gen10 - Turnover Differential")
            print("g - Go Back")
            while True:
                stat_input = input("Enter your choice: ").strip()
                if stat_input in valid_stats:
                    print_selected_stats(stat_input)
                    break
                elif stat_input == "g":
                    break
                else:
                    print("Invalid input.\n")
                    continue
        
        elif stat_type_input == "2":
            print("\nWhat stat would you like to rank teams by?")
            pass
        
        elif stat_type_input == "3":
            print("\nWhat stat would you like to rank teams by?")
            pass
        
        elif stat_type_input == "4":
            print("\nWhat stat would you like to rank teams by?")
            pass
        
        elif stat_type_input == "5":
            print("\nWhat stat would you like to rank teams by?")
            pass
        
        elif stat_type_input == "6":
            print("\nWhat stat would you like to rank teams by?")
            pass
        
        elif stat_type_input == "7":
            print("\nWhat stat would you like to rank teams by?")
            pass
        
        elif stat_type_input == "8":
            print("\nWhat stat would you like to rank teams by?")
            pass
        
        elif stat_type_input == "9":
            print("\nWhat stat would you like to rank teams by?")
            pass
        
        elif stat_type_input == "10":
            print("\nWhat stat would you like to rank teams by?")
            pass
        
        elif stat_type_input == "11":
            print("\nWhat stat would you like to rank teams by?")
            pass
        
        elif stat_type_input == "q":
            break
        
        else:
            print("Invalid input.")
            continue



if __name__ == "__main__":
    main()




# ONE TEAM AT A TIME
# Ask user to input name of team
# Match name of team to ESPN's team id
    # I could make a module that contains this data
# Pull team stats from ESPN

# ALL TEAMS RANKED AT ONCE
# Ask user to input stat metric
# Pull the data for that metric from each team
    # Probably will have to use a range for this
    # Maybe a "for team in teams:" after making the team_id module a list???
# Rank accordingly

