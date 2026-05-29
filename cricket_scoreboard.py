import json
import os

# ==========================================
# HEADER SECTION
# This function prints the project title
# ==========================================

def show_header():
    # Print divider lines
    print("="*60)
    print("="*60)

    # Print main project title
    print("""***********************************************************
* 🏏  ANKIT'S CRICKET MANAGEMENT ENGINE - RESUME PRO  🏏  *
***********************************************************""")

    # Print ending divider lines
    print("="*60)
    print("="*60 + "\n")

def divider():
    print("=" * 60)

def divider_1():
    print("-" * 60)

# ==========================================
# SAVE MATCH STATE
# ==========================================

def save_match_state(data):
    with open("match_history.json", "w") as f:
        json.dump(data, f, indent=4)

# ==========================================
# LOAD MATCH STATE
# ==========================================

def load_match_state():
    if os.path.exists("match_history.json"):
        with open("match_history.json", "r") as f:
            return json.load(f)
    return None

# Call header function at program start
show_header()

# ==========================================
# INPUT SECTION
# This section takes match setup inputs
# ==========================================

# Function to get valid team name (non-empty input)
def get_team_name(prompt):
    while True:
        name = input(prompt).strip()
        if name:
            return name.title()
        print("Invalid name, try again.")

def get_valid_number(prompt, default_value):
    value = input(prompt).strip()

    if not value:
        print(f"Default value {default_value} set.")
        return default_value

    if not value.isdigit():
        print(f"Invalid input! Default value {default_value} set.")
        return default_value

    return int(value)

# --- Get Team Names ---
team_a = get_team_name("Team A Name: ")
team_b = get_team_name("Team B Name: ")

# --- Get Match Settings ---
total_over_limit = int(get_valid_number("Overs: ", 20))
total_wicket_limit = int(get_valid_number("Total wickets (Default 10): ", 10))

# ==========================================
# TOSS SECTION
# Handles toss winner and decision
# ==========================================

def toss_section(team_a, team_b):
    print("\n--- TOSS TIME ---")

    while True:
        toss_winner = input(
            f"Toss kisne jeeta? ({team_a}/{team_b}): "
        ).title()

        if toss_winner in [team_a, team_b]:
            break

        print("Invalid team! Try again.")

    decision = input(
        f"{toss_winner} ne kya chuna? (Bat/Bowl): "
    ).title()

    decision = decision if decision in ["Bat","Bowl"] else "Bat"

    # Decide batting order
    if (
        (toss_winner == team_a and decision == "Bat")
        or
        (toss_winner == team_b and decision == "Bowl")
    ):
        batting_first = team_a
        batting_second = team_b
    else:
        batting_first = team_b
        batting_second = team_a

    # Show toss result
    print(f"\n🏏 Toss Winner: {toss_winner}")
    print(f"Decision: {decision}")

    print(f"\n👉 {batting_first} will bat first.")
    print(f"👉 {batting_second} will bowl first.")

    return batting_first, batting_second

# --- Execute Toss ---
batting_first, batting_second = toss_section(team_a, team_b)

# ==========================================
# UTILITY SECTION
# Common helper functions
# ==========================================

# Function to get valid player name from squad
def get_player_name(prompt, squad):
    while True:
        name = input(prompt).title()

        # Check if player exists in squad
        if name in squad:
            return name

        print("Invalid player! Select from squad list.")

# ==========================================
# PLAY INNINGS SECTION
# Main match engine for batting
# ==========================================

def play_innings(team_name, target=None):
    divider()
    print(f"\n--- {team_name} Innings Start ---")

    # Try to load previous match
    match_data = load_match_state()

    if match_data and match_data.get("team") == team_name:
        resume_choice = input(
            "Resume previous match? (y/n): "
        ).lower()

        if resume_choice == "y":
            print("🔄 Previous match found!")

            total_runs = match_data.get("runs", 0)
            total_wickets = match_data.get("wickets", 0)
            over_count = match_data.get("overs", 0)
            ball_count = match_data.get("balls", 0)

            print(
                f"Recovered Score: "
                f"{total_runs}/{total_wickets} "
                f"({over_count}.{ball_count})"
            )

            resume = True
        else:
            match_data = None
            resume = False

            total_runs = 0
            total_wickets = 0
            over_count = 0
            ball_count = 0
    else:
        resume = False

        total_runs = 0
        total_wickets = 0
        over_count = 0
        ball_count = 0

    squad = []

    # Get squad players
    if not resume:
        print(f"\nEnter squad for {team_name}")
        for i in range(1, total_wicket_limit + 2):
            player = input(
                f"Player {i} name: "
            ).title()
            squad.append(player)
    else:
        print("🔄 Resume mode active")

        # Load real players from saved data
        striker = match_data.get("striker")
        non_striker = match_data.get("non_striker")
        stats = match_data.get("stats", {})

        # Create squad from stats keys
        squad = list(stats.keys())
        divider()

    # Select opening players
    if not resume:
        striker = get_player_name(
            f"Opening Striker ({team_name}): ",
            squad
        )

        while True:
            non_striker = get_player_name(
                f"Opening Non-Striker ({team_name}): ",
                squad
            )

            if non_striker != striker:
                break
    else:
        striker = match_data.get("striker")
        non_striker = match_data.get("non_striker")

    print(
        f"\nOpening Pair: {striker} & {non_striker}"
    )

    # Track played players
    if not resume:
        played_players = [striker, non_striker]
    else:
        # BUG FIX 1: Populate played_players with anyone who has faced balls in resume mode
        played_players = [striker, non_striker]
        for p in stats:
            if stats[p]["balls"] > 0 and p not in played_players:
                played_players.append(p)

    divider()

    # Player statistics dictionary
    if not resume:
        stats = {}
        for player in squad:
            stats[player] = {
                "runs": 0,
                "balls": 0,
                "fours": 0,
                "six": 0
            }

    print("\nScore initialized.")

    # BUG FIX 2: Correctly initialize balls_played in case of resume mode
    balls_played = over_count * 6 + ball_count

    # ==========================================
    # BALL INPUT LOOP
    # ==========================================

    while over_count < total_over_limit and total_wickets < total_wicket_limit:
        run_input = input(
            f"{over_count}.{ball_count+1} | "
            f"{striker} on strike: "
        ).strip()

        # Manual break option
        if run_input.lower() == "end":
             print("\n⛔ Innings stopped manually.")
             break
            
        # Check wicket
        if run_input == "w":
            total_wickets += 1
            ball_count += 1
            stats[striker]["balls"] += 1
            print(f"OUT! {striker} is out!")

            # Check if innings still continues
            if total_wickets < total_wicket_limit:
                # Get remaining players
                remaining_players = [
                    p for p in squad
                    if p not in played_players
                ]

                print("Remaining Players:", remaining_players)

                if remaining_players:
                    new_batter = get_player_name(
                        "New batsman: ",
                        remaining_players
                    )
                    striker = new_batter
                    played_players.append(striker)
                else:
                    print("No players left!")
            else:
                print("All wickets down!")

        # Penalty 5 runs
        elif run_input == "p5":
            total_runs += 5
            print("⚠️ 5 RUN PENALTY ADDED! (Ball not counted)")

        # Wide with runs (wd+X)
        elif run_input.startswith("wd+"):
            try:
                extra = int(run_input.split("+")[1])
                if 0 <= extra <= 6:
                    total_runs += 1 + extra
                    print(f"Wide + {extra} runs!")

                    # BUG FIX 3: Wide runs are team extras, NOT individual batsman runs.
                    # We do NOT add extra to stats[striker]["runs"]

                    # Strike change if odd runs
                    if extra % 2 != 0:
                        striker, non_striker = non_striker, striker
                else:
                    print("Invalid extra runs!")
            except:
                print("Invalid wide format!")

        # Wide ball only
        elif run_input == "wd":
            total_runs += 1
            print("Wide ball! (Ball not counted)")
        
        # No ball with runs (nb+X)
        elif run_input.startswith("nb+"):
            try:
                extra = int(run_input.split("+")[1])
                if 0 <= extra <= 6:
                    total_runs += 1 + extra
                    print(f"No ball + {extra} runs!")

                    # BUG FIX 4: No-ball runs run off the bat ARE credited to the batsman,
                    # and the ball is added to the batsman's balls faced.
                    stats[striker]["runs"] += extra
                    stats[striker]["balls"] += 1
                    if extra == 4:
                         stats[striker]["fours"] += 1
                    if extra == 6:
                         stats[striker]["six"] += 1

                    # Strike change if odd runs
                    if extra % 2 != 0:
                        striker, non_striker = non_striker, striker
                else:
                    print("Invalid extra runs!")
            except:
                print("Invalid no ball format!")

        # No ball
        elif run_input == "nb":
            total_runs += 1
            # A no-ball counts as a ball faced for the batsman
            stats[striker]["balls"] += 1
            print("No ball! (Ball not counted in the over)")

        # Normal runs    
        elif run_input.isdigit():
            runs = int(run_input)
            if runs <= 6:
                 total_runs += runs
                 ball_count += 1

                 # Player stats update
                 stats[striker]["runs"] += runs
                 stats[striker]["balls"] += 1

                 if runs == 4:
                     stats[striker]["fours"] += 1
                 if runs == 6:
                     stats[striker]["six"] += 1

                 if runs % 2 != 0:
                     striker, non_striker = non_striker, striker
            else:
                 print("Invalid input! Score cannot be more than 6 runs per ball.")

        # BUG FIX 5: Handle unrecognized inputs
        else:
             print("Invalid input! Use (0-6, w, wd, nb, wd+X, nb+X, p5, or end).")

        # Over complete
        if ball_count == 6:
            over_count += 1
            ball_count = 0
            striker, non_striker = non_striker, striker
            print("Over completed!")
  
        # Show current score
        print(
             f"Score: "
             f"{total_runs}/{total_wickets} "
             f"({over_count}.{ball_count})"
        )

        # Save match progress
        save_match_state({
            "team": team_name,
            "runs": total_runs,
            "wickets": total_wickets,
            "overs": over_count,
            "balls": ball_count,
            "striker": striker,
            "non_striker": non_striker,
            "stats": stats
        })

        # Calculate balls played
        balls_played = over_count * 6 + ball_count

        # Calculate Run Rate
        if balls_played > 0:
             run_rate = (total_runs / balls_played) * 6
             print(f"Run Rate: {run_rate:.2f}")

        # Remaining balls calculation
        balls_left = (total_over_limit * 6) - balls_played

        if target is not None:
            runs_needed = target - total_runs
            if runs_needed > 0:
                print(
                    f"Needs {runs_needed} runs "
                    f"in {balls_left} balls"
                )
                if balls_left > 0:
                    rrr = (runs_needed / balls_left) * 6
                    print(
                        f"Required RR: {rrr:.2f}"
                    )

        # Stop if target achieved
        if target is not None and total_runs >= target:
             print("\n🎯 Target achieved!")
             break

    divider()

    print("PLAYER SCORECARD")
    print(f"{'Player':<12} {'R':<4} {'B':<4} {'4s':<4} {'6s':<4} {'SR':<6}")
    for player in stats:
        s = stats[player]
        if s["balls"] == 0:
             continue

        sr = (s["runs"] / s["balls"]) * 100
        print(
             f"{player:<12} "
             f"{s['runs']:<4} "
             f"{s['balls']:<4} "
             f"{s['fours']:<4} "
             f"{s['six']:<4} "
             f"{sr:.2f}"
            )

    # ==========================================
    # TOP SCORER FINDER
    # ==========================================

    top_player = None
    top_runs = -1

    for player in stats:
        runs = stats[player]["runs"]
        if runs > top_runs:
            top_runs = runs
            top_player = player

    if top_player is not None and stats[top_player]["balls"] > 0:
        balls = stats[top_player]["balls"]
        sr = (top_runs / balls) * 100

        divider_1()
        print("⭐ TOP SCORER")
        print(
            f"{top_player} – "
            f"{top_runs} runs "
            f"({balls} balls, SR: {sr:.2f})"
        )

    # ==========================================
    # MAN OF THE MATCH FINDER
    # ==========================================

    mom_player = None
    mom_points = -1

    for player in stats:
         s = stats[player]
         # Points calculation
         points = (
             s["runs"]
             + s["fours"]
             + (s["six"] * 2)
         )

         # BUG FIX 6: Ensure Man of the Match actually played (faced balls > 0)
         if points > mom_points and s["balls"] > 0:
             mom_points = points
             mom_player = player

    # Print Man of the Match
    if mom_player is not None and mom_points > 0:
         s = stats[mom_player]
         print("\n🏆 MAN OF THE MATCH")
         print(
            f"{mom_player} – "
            f"{s['runs']} runs, "
            f"{s['fours']} fours, "
            f"{s['six']} sixes"
        )

    if balls_played > 0:
         final_rr = (total_runs / balls_played) * 6
    else:
         final_rr = 0

    print(
         f"\nFinal Run Rate: {final_rr:.2f}"
     )
    
    return total_runs, total_wickets, over_count, ball_count

# ==========================================
# FIRST INNINGS EXECUTION
# ==========================================

# Start first innings
score1, wickets1, overs1, balls1 = play_innings(batting_first)

divider_1()

print(f"\n{batting_first} scored {score1}/{wickets1} ({overs1}.{balls1} overs)")

# Set target
target = score1 + 1

print(f"\n🎯 Target for {batting_second}: {target} runs")

# Start second innings
score2, wickets2, overs2, balls2 = play_innings(
    batting_second,
    target
)

divider()

print(
    f"\n{batting_second} scored "
    f"{score2}/{wickets2} "
    f"({overs2}.{balls2} overs)"
)

# ==========================================
# RESULT SECTION
# ==========================================

if score2 >= target:
    wickets_left = total_wicket_limit - wickets2
    print(
        f"\n🏆 {batting_second} won "
        f"by {wickets_left} wickets!"
    )
elif score2 == score1:
    print("\n🤝 Match Tied!")
else:
    runs_left = target - score2
    print(
        f"\n🏆 {batting_first} won "
        f"by {runs_left} runs!"
    )

# Delete saved match after completion
if os.path.exists("match_history.json"):
    os.remove("match_history.json")
    print("🧹 Saved match cleared.")
