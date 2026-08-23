import pandas as pd

df = pd.read_csv("season-0910.csv")

#print(df.shape)
#print(df.columns.tolist)
#print(df.head(15))

Team = "Man United"
Team_matches = df[(df['HomeTeam'] == Team) | (df["AwayTeam"] == Team)]

def result(row):
    if row["HomeTeam"] == Team:
        if row["FTHG"] > row["FTAG"]:
            return "Win"
        elif row["FTAG"] > row["FTHG"]:
            return "Loss"
        else:
            return "Draw"
    else:
        if row["AwayTeam"] == Team:
            if row["FTAG"] > row["FTHG"]:
                return "Win"
            elif row["FTHG"] > row["FTAG"]:
                return "Loss"
            else:
                return "Draw"

Team_matches["Result"] = Team_matches.apply(result, axis=1)
print(Team_matches["Result"].value_counts)

results = Team_matches["Result"].value_counts()
wins = results.get("Win", 0)
losses = results.get("Loss", 0)
draws = results.get("Draw", 0)

print(f"{Team} - Wins: {wins}, Losses: {losses}, Draws: {draws}")