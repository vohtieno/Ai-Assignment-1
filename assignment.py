import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("results.csv")

# Convert the date column to datetime objects immediately
df["date"] = pd.to_datetime(df["date"])

# Display the first few rows to confirm it loaded correctly
print(df.head())

# The first element of shape (index 0) is the number of rows
total_matches = df.shape[0]
print("\nTotal Matches:", total_matches)

earliest_date = df["date"].min()
latest_date = df["date"].max()
print("Earliest Date:", earliest_date)
print("Latest Date:", latest_date)

unique_countries = df["country"].nunique()
print("Unique Countries:", unique_countries)

# .idxmax() gives us the name of the index with the highest value (the team name)
most_frequent_home = df["home_team"].value_counts().idxmax()
print("Most Frequent Home Team:", most_frequent_home)


# Create a new column 'total_goals'
df["total_goals"] = df["home_score"] + df["away_score"]

# Print the first few rows to check if the new column exists
print(df[["home_score", "away_score", "total_goals"]].head())

avg_goals = df["total_goals"].mean()
print(f"Average goals per match: {avg_goals}")

max_goals = df["total_goals"].max()
print(f"Highest goal count in a single match: {max_goals}")

# Show the full details of that match
match_with_max_goals = df[df["total_goals"] == max_goals]
print(match_with_max_goals)

#Are more goals scored at home or away?
total_home_goals = df["home_score"].sum()
total_away_goals = df["away_score"].sum()

print(f"Total Home Goals: {total_home_goals}")
print(f"Total Away Goals: {total_away_goals}")

if total_home_goals > total_away_goals:
    print("More goals are scored at home.")
else:
    print("More goals are scored away.")

# D. What is the most common total goals value?
# .mode() returns a Series (list), so we take the first item [0]
most_common_goals = df["total_goals"].mode()[0]
print(f"Most common total goals per match: {most_common_goals}")

#1. Create the Match Outcome Column

# Define the function
def match_result(row):
    if row["home_score"] > row["away_score"]:
        return "Home Win"
    elif row["home_score"] < row["away_score"]:
        return "Away Win"
    else:
        return "Draw"

# Apply the function to create a new column called 'result'
df["result"] = df.apply(match_result, axis=1)

# Print the first few rows to check the new 'result' column
print(df[["home_team", "away_team", "home_score", "away_score", "result"]].head())

#What percentage of matches are home wins?

# value_counts(normalize=True) gives fractions. Multiply by 100 for percentage.
outcome_counts = df["result"].value_counts(normalize=True) * 100
print(f"Percentage of Home Wins: {outcome_counts['Home Win']:.2f}%")
print(f"Percentage of Draws: {outcome_counts['Draw']:.2f}%")
print(f"Percentage of Away Wins: {outcome_counts['Away Win']:.2f}%")

#Does home advantage exist?
if outcome_counts['Home Win'] > outcome_counts['Away Win']:
    print("Yes, home advantage exists (Home wins are more frequent than Away wins).")
else:
    print("No, home advantage does not appear to exist.")


# Which country has the most wins historically?

# 1. Get all teams that won while playing at Home
home_winners = df[df["result"] == "Home Win"]["home_team"]

# 2. Get all teams that won while playing Away
away_winners = df[df["result"] == "Away Win"]["away_team"]

# 3. Combine them into one series
all_winners = pd.concat([home_winners, away_winners])

# 4. Count the most frequent winner
most_wins_team = all_winners.value_counts().idxmax()
total_wins_count = all_winners.value_counts().max()

print(f"Team with the most wins historically: {most_wins_team} ({total_wins_count} wins)")

# Chart 1: Histogram

# Create a figure size (optional, makes it bigger)
plt.figure(figsize=(10, 6))

# Create the histogram
# bins=20 splits the data into 20 bars
df["total_goals"].hist(bins=20, edgecolor='black')

# Add titles and labels
plt.title("Distribution of Total Goals Per Match")
plt.xlabel("Total Goals")
plt.ylabel("Number of Matches")

# Display the plot
plt.show()

# Chart2: Bar Chart of Match outcomes

plt.figure(figsize=(8, 6))

# Count the results and plot a bar chart
# We use .value_counts() to get the totals for each category
df["result"].value_counts().plot(kind='bar', color=['skyblue', 'lightgreen', 'salmon'])

plt.title("Match Outcomes")
plt.xlabel("Result")
plt.ylabel("Count")

plt.show()

# Chart3: Top 10 teams by total wins

# Re-create the winners list (just in case)
home_winners = df[df["result"] == "Home Win"]["home_team"]
away_winners = df[df["result"] == "Away Win"]["away_team"]
all_winners = pd.concat([home_winners, away_winners])

plt.figure(figsize=(12, 6))

# Get the top 10 teams and plot them
all_winners.value_counts().head(10).plot(kind='bar', color='orange')

plt.title("Top 10 Teams by Total Wins")
plt.xlabel("Team")
plt.ylabel("Total Wins")
plt.xticks(rotation=45) # Rotates the country names so they are readable

plt.show()






