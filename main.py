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

        # GENERAL STATS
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
        
        # SCORING STATS
        elif stat_type_input == "2":
            print("\nWhat stat would you like to rank teams by?")
            print("scor1 - Rushing Touchdowns")
            print("scor2 - Receiving Touchdowns")
            print("scor3 - Return Touchdowns")
            print("scor4 - Total Touchdowns")
            print("scor5 - Field Goals Made")
            print("scor6 - Extra Points Made")
            print("scor7 - Total 2-Point Conversions")
            print("scor8 - Total Points")
            print("scor9 - Points Per Game")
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

        # DOWNS STATS
        elif stat_type_input == "3":
            print("\nWhat stat would you like to rank teams by?")
            print("down1 - First Downs")
            print("down2 - Rushing First Downs")
            print("down3 - Passing First Downs")
            print("down4 - First Downs Received by Penalty")
            print("down5 - Third Down Conversions")
            print("down6 - Third Down Attempts")
            print("down7 - Third Down Conversion Percentage")
            print("down8 - Fourth Down Conversions")
            print("down9 - Fourth Down Attempts")
            print("down10 - Fourth Down Conversion Percentage")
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
        
        # PASSING STATS
        elif stat_type_input == "4":
            print("\nWhat stat would you like to rank teams by?")
            print("pass1 - Completion Percentage")
            print("pass2 - Completions")
            print("pass3 - Interception Percentage")
            print("pass4 - Interceptions")
            print("pass5 - Longest Pass")
            print("pass6 - Net Passing Yards")
            print("pass7 - Net Passing Yards Per Game")
            print("pass8 - Passing Attempts")
            print("pass9 - Passing Touchdown Percentage")
            print("pass10 - Passing Touchdowns")
            print("pass11 - QB Passer Rating")
            print("pass12 - Total Sacks")
            print("pass13 - Sack Yards Lost")
            print("pass14 - Yards Per Pass Attempt")
            print("pass15 - Passing Yards")
            print("pass16 - Passing Fumbles Lost")
            print("pass17 - Passing Yards Per Game")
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
        
        # RECEIVING STATS
        elif stat_type_input == "5":
            print("\nWhat stat would you like to rank teams by?")
            print("rec1 - Receiving Touchdowns")
            print("rec2 - Receiving Targets")
            print("rec3 - Receptions")
            print("rec4 - Receiving Yards")
            print("rec5 - Yards Per Reception")
            print("rec6 - Longest Reception")
            print("rec7 - Receiving Yards Per Game")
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
        
        # RUSHING STATS
        elif stat_type_input == "6":
            print("\nWhat stat would you like to rank teams by?")
            print("rush1 - Rushing Touchdowns")
            print("rush2 - Rushing Attempts")
            print("rush3 - Rushing Yards")
            print("rush4 - Yards Per Rush Attempt")
            print("rush5 - Longest Rush")
            print("rush6 - Rushing Yards Per Game")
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
        
        # DEFENSIVE STATS
        elif stat_type_input == "7":
            print("\nWhat stat would you like to rank teams by?")
            print("def1 - Solo Tackles")
            print("def2 - Assist Tackles")
            print("def3 - Total Tackles")
            print("def4 - Sacks")
            print("def5 - Sack Yards")
            print("def6 - Passes Defended")
            print("def7 - Interceptions")
            print("def8 - Interception Yards")
            print("def9 - Average Interception Return Yards")
            print("def10 - Longest Interception Return")
            print("def11 - Interception Touchdowns")
            print("def12 - Kicks Blocked")
            print("def13 - Tackles For Loss")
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
        
        # RETURNING STATS
        elif stat_type_input == "8":
            print("\nWhat stat would you like to rank teams by?")
            print("ret1 - Kick Returns")
            print("ret2 - Kick Return Yards")
            print("ret3 - Yards Per Kick Return")
            print("ret4 - Longest Kick Return")
            print("ret5 - Kick Return Touchdowns")
            print("ret6 - Punt Returns")
            print("ret7 - Punt Return Yards")
            print("ret8 - Yards Per Punt Return")
            print("ret9 - Longest Punt Return")
            print("ret10 - Punt Return Touchdowns")
            print("ret11 - Punt Return Fair Catches")
            print("ret12 - Kick Return Fumbles Lost")
            print("ret13 - Punt Return Fumbles Lost")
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
        
        # KICKING STATS
        elif stat_type_input == "9":
            print("\nWhat stat would you like to rank teams by?")
            print("kick1 - Field Goals Made")
            print("kick2 - Field Goal Attempts")
            print("kick3 - Field Goal Percentage")
            print("kick4 - Longest Field Goal Made")
            print("kick5 - Field Goal Attempts (1-19 yds)")
            print("kick6 - Field Goal Attempts (20-29 yds)")
            print("kick7 - Field Goal Attempts (30-39 yds)")
            print("kick8 - Field Goal Attempts (40-49 yds)")
            print("kick9 - Field Goal Attempts (50+ yds)")
            print("kick10 - Extra Points Made")
            print("kick11 - Extra Point Attempts")
            print("kick12 - Extra Point Percentage")
            print("kick13 - Field Goals Made (1-19 yds)")
            print("kick14 - Field Goals Made (20-29 yds)")
            print("kick15 - Field Goals Made (30-39 yds)")
            print("kick16 - Field Goals Made (40-49 yds)")
            print("kick17 - Field Goals Made (50+ yds)")
            print("kick18 - Total Kicking Points")
            print("kick19 - Touchback Percentage")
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
        
        # PUNTING STATS
        elif stat_type_input == "10":
            print("\nWhat stat would you like to rank teams by?")
            print("punt1 - Punts")
            print("punt2 - Punt Yards")
            print("punt3 - Longest Punt")
            print("punt4 - Gross Average Punt Yards")
            print("punt5 - Net Average Punt Yards")
            print("punt6 - Punts Blocked")
            print("punt7 - Punts Inside 20-yd Line")
            print("punt8 - Punt Returns")
            print("punt9 - Punt Return Yards")
            print("punt10 - Yards Per Punt Return")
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
        
        # FUMBLE STATS
        elif stat_type_input == "11":
            print("\nWhat stat would you like to rank teams by?")
            print("fum1 - Fumbles")
            print("fum2 - Fumbles Forced")
            print("fum3 - Fumbles Recovered")
            print("fum4 - Fumbles Recovered for Touchdown")
            print("fum5 - Fumbles Lost")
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
        
        # QUIT
        elif stat_type_input == "q":
            break
        
        # INVALID INPUT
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

