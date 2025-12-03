import csv

def load_ids():
    """Load ids from team_ids.csv and return a list of dictionaries."""

    ids = []

    with open("team_ids.csv", newline = "") as file:
        reader = csv.DictReader(file)
        for row in reader:
            team_info = {
                "team": row["team"],
                "id": row["id"],
            }
            ids.append(team_info)

    return ids