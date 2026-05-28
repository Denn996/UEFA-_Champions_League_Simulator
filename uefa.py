import random

print("*" * 50)
print("   🏆 UEFA CHAMPIONS LEAGUE 🏆   ")
print("*" * 50)

# 1. Define the teams in our group
teams = ["Real Madrid", "Bayern Munich", "Arsenal", "AC Milan", "Liverpool", "Chelsea", "Barcelona", "PSG", "Juventus", "Atletico Madrid", "Man city", "Dortmund", "Porto", "Inter Milan", "Aston Villa", "Newcastle", "Napoli", "leipzig", "Benfica", "Man united"]

print("\nWelcome to the UEFA Champions League! The teams competing are:")
for team in teams:
    print(f"- {team}")

# 2. Set up the scoreboard
# We use a dictionary to track multiple stats for each team at the same time
group_table = {
    "Real Madrid": {"points": 0, "goals_for": 0, "goals_against": 0},
    "Bayern Munich": {"points": 0, "goals_for": 0, "goals_against": 0},
    "Arsenal": {"points": 0, "goals_for": 0, "goals_against": 0},
    "AC Milan": {"points": 0, "goals_for": 0, "goals_against": 0},
    "Liverpool": {"points": 0, "goals_for": 0, "goals_against": 0},
    "Chelsea": {"points": 0, "goals_for": 0, "goals_against": 0},
    "Barcelona": {"points": 0, "goals_for": 0, "goals_against": 0},
    "PSG": {"points": 0, "goals_for": 0, "goals_against": 0},
    "Juventus": {"points": 0, "goals_for": 0, "goals_against": 0},
    "Atletico Madrid": {"points": 0, "goals_for": 0, "goals_against": 0},
    "Man city": {"points": 0, "goals_for": 0, "goals_against": 0},
    "Dortmund": {"points": 0, "goals_for": 0, "goals_against": 0},
    "Porto": {"points": 0, "goals_for": 0, "goals_against": 0},
    "Inter Milan": {"points": 0, "goals_for": 0, "goals_against": 0},
    "Aston Villa": {"points": 0, "goals_for": 0, "goals_against": 0},
    "Newcastle": {"points": 0, "goals_for": 0, "goals_against": 0},
    "Napoli": {"points": 0, "goals_for": 0, "goals_against": 0},
    "leipzig": {"points": 0, "goals_for": 0, "goals_against": 0},
    "Benfica": {"points": 0, "goals_for": 0, "goals_against": 0},
    "Man united": {"points": 0, "goals_for": 0, "goals_against": 0}
}

print("\nTournament initialized. All teams are currently on 0 points.")
print("-" * 50)

# ==========================================
# PHASE 2: Playing the Matches
# ==========================================
print("\n--- ⚽ MATCH RESULTS ⚽ ---")

# The outer loop picks the first team
for i in range(len(teams)):
    
    # The inner loop picks the second team (starting one space ahead so they don't play themselves)
    for j in range(i + 1, len(teams)):
        
        team1 = teams[i]
        team2 = teams[j]
        
        # 1. Simulate the match (Generate random goals between 0 and 4)
        team1_goals = random.randint(0, 4)
        team2_goals = random.randint(0, 4)
        
        print(f"{team1} {team1_goals} - {team2_goals} {team2}")
        
        # 2. Update Goals For and Goals Against in our dictionary
        group_table[team1]["goals_for"] += team1_goals
        group_table[team1]["goals_against"] += team2_goals
        
        group_table[team2]["goals_for"] += team2_goals
        group_table[team2]["goals_against"] += team1_goals
        
        # 3. Update Points using control flow
        if team1_goals > team2_goals:
            # Team 1 wins
            group_table[team1]["points"] += 3
        elif team2_goals > team1_goals:
            # Team 2 wins
            group_table[team2]["points"] += 3
        else:
            # It is a draw
            group_table[team1]["points"] += 1
            group_table[team2]["points"] += 1

print("-" * 50)

# ==========================================
# PHASE 3: Calculating and Printing the Table
# ==========================================
print("\n" + "=" * 50)
print("       🏆 FINAL GROUP STAGE STANDINGS 🏆       ")
print("=" * 50)

# Print the table header with f-string alignment
print(f"{'TEAM':<15} | {'PTS':<3} | {'GF':<3} | {'GA':<3} | {'GD':<3}")
print("-" * 50)

# 1. Sort the teams
# We tell Python to sort the dictionary based on Points, from highest to lowest (reverse=True)
# The 'lambda' is just a mini-rule telling Python exactly where to find the points
sorted_teams = sorted(group_table.items(), key=lambda item: item[1]['points'], reverse=True)

# 2. Loop through our newly sorted list and print the stats
for team_data in sorted_teams:
    team_name = team_data[0]    # The name of the team (e.g., "Real Madrid")
    stats = team_data[1]        # The dictionary holding their points and goals
    
    # Extract the stats into easy-to-read variables
    points = stats['points']
    gf = stats['goals_for']
    ga = stats['goals_against']
    
    # Calculate Goal Difference (Goals Scored minus Goals Conceded)
    gd = gf - ga 
    
    # Print the perfectly aligned row!
    # Notice we use the exact same spacing spacing as the header above
    print(f"{team_name:<15} | {points:<3} | {gf:<3} | {ga:<3} | {gd:<3}")

print("=" * 50 + "\n")