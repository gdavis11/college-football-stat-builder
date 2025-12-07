import requests
import csv
import utils
import stat_ids



def load_team_ids():
    teams = []
    with open("team_ids.csv", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            team = {
                "team_name": row["team"],
                "team_id": row["id"]
            }
            teams.append(team)
    return teams








def main():
    print("Welcome to the College Football Stat Builder!")

    teams = load_team_ids()

    ids = utils.load_ids()

    url = f"https://site.web.api.espn.com/apis/site/v2/sports/football/college-football/teams/{ids[15]["id"]}/statistics"

    response = requests.get(url)
    data = response.json()

    #print(f"{data["results"]["stats"]["categories"][0]["stats"][5]["displayName"]}: {data["results"]["stats"]["categories"][0]["stats"][5]["value"]}")

    
    
    while True:
        print("\n\nWhat stat type would you like to rank teams by?")
        print("1 - General Offense")
        print("2 - Passing")
        print("3 - Rushing")
        print("q - Quit")
        stat_type_input = input("Enter your choice (1-3 or q): ").strip()

        if stat_type_input == "1":
            print("\nWhat stat would you like to rank fans by?")
            print("o1 - Games Played")
            print("o2 - Total Yards")
            print("o3 - Total Yards Per Game")
            print("o4 - Total Points")
            print("o5 - Total Points Per Game")
            print("o6 - Total Touchdowns")
            print("o7 - Total Touchdowns Per Game")
            print("o8 - Total Offensive Plays")
            while True:
                stat_input = input("Enter your choice (o1-o8): ")
                if stat_input == "o1":
                    for team in teams:
                        print(f"{team["team_name"]}: {stat_ids.games_played_name} = {stat_ids.games_played}")
                    break
                elif stat_input == "o2":
                    for team in teams:
                        print(f"{team["team_name"]}: {stat_ids.total_yds_name} = {stat_ids.total_yds}")
                        stat_ids.selected_stats(stat_input)
                    break
                elif stat_input == "o3":
                    pass
                elif stat_input == "o4":
                    pass
                elif stat_input == "o5":
                    pass
                elif stat_input == "o6":
                    pass
                elif stat_input == "o7":
                    pass
                elif stat_input == "o8":
                    pass
                else:
                    print("Invalid input.")
                    return
            pass
        elif stat_type_input == "2":
            pass
        elif stat_type_input == "3":
            pass
        elif stat_type_input == "q":
            break
        else:
            print("Invalid input.")
            return

    pass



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

