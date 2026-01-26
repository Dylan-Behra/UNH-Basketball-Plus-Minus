# Hello UNH Basketball
# Let's Calculate some +/-!

import re
import pdfplumber
import os

# Score of the game!
score = {"UNH": 0, "Opponent": 0}

# This is the dictionary we'll use for team stats
team_stats = {
    "UNH": {
        "2FGM": 0,
        "2FGm": 0,
        "3FGM": 0,
        "3FGm": 0,
        "FTM": 0,
        "FTm": 0,
        "OREB": 0,
        "DREB": 0,
        "AST": 0,
        "STL": 0,
        "BLK": 0,
        "TO": 0,
    },
    "Opponent": {
        "2FGM": 0,
        "2FGm": 0,
        "3FGM": 0,
        "3FGm": 0,
        "FTM": 0,
        "FTm": 0,
        "OREB": 0,
        "DREB": 0,
        "AST": 0,
        "STL": 0,
        "BLK": 0,
        "TO": 0,
    }
}

# This is the dictionary we'll use to identify the roster and store player stats
player_stats = {
    "00": {"name": "PISSIS,SAMI", "time_played": 0, "+/-": 0, "rebound_margin": 0, "assist_margin": 0, "turnover_margin": 0},
    "02": {"name": "HAMELIN,JAWARIE", "time_played": 0, "+/-": 0, "rebound_margin": 0, "assist_margin": 0, "turnover_margin": 0},
    "03": {"name": "SAUNDERS,DYLAN", "time_played": 0, "+/-": 0, "rebound_margin": 0, "assist_margin": 0, "turnover_margin": 0},
    "04": {"name": "BADRU,KHALIL", "time_played": 0, "+/-": 0, "rebound_margin": 0, "assist_margin": 0, "turnover_margin": 0},
    "05": {"name": "MIDDLETON,CALEB", "time_played": 0, "+/-": 0, "rebound_margin": 0, "assist_margin": 0, "turnover_margin": 0},
    "10": {"name": "MCCOMB III,ANTHONY", "time_played": 0, "+/-": 0, "rebound_margin": 0, "assist_margin": 0, "turnover_margin": 0},
    "11": {"name": "SANFORD,NICHOLAS", "time_played": 0, "+/-": 0, "rebound_margin": 0, "assist_margin": 0, "turnover_margin": 0},
    "12": {"name": "BASTIANONI,GIANCARLO", "time_played": 0, "+/-": 0, "rebound_margin": 0, "assist_margin": 0, "turnover_margin": 0},
    "13": {"name": "SUNDERLAND,REX", "time_played": 0, "+/-": 0, "rebound_margin": 0, "assist_margin": 0, "turnover_margin": 0},
    "14": {"name": "SIEWRUK,ANTONI", "time_played": 0, "+/-": 0, "rebound_margin": 0, "assist_margin": 0, "turnover_margin": 0},
    "15": {"name": "POSER,DAVIDE", "time_played": 0, "+/-": 0, "rebound_margin": 0, "assist_margin": 0, "turnover_margin": 0},
    "21": {"name": "OKPOMO,EMMANUEL", "time_played": 0, "+/-": 0, "rebound_margin": 0, "assist_margin": 0, "turnover_margin": 0},
    "22": {"name": "MALVEY,DOMENIC", "time_played": 0, "+/-": 0, "rebound_margin": 0, "assist_margin": 0, "turnover_margin": 0},
    "24": {"name": "O'NEILL,JON", "time_played": 0, "+/-": 0, "rebound_margin": 0, "assist_margin": 0, "turnover_margin": 0},
    "33": {"name": "WOODYARD,TREY", "time_played": 0, "+/-": 0, "rebound_margin": 0, "assist_margin": 0, "turnover_margin": 0}
}


# Creating a function that will let us work with the PDF format of the game logs
def extract_PDF_text(pdf_file):
    with pdfplumber.open(pdf_file) as pdf:
        pdf_content = ""
        # Extract text from pages and make it a variable the function will return
        for page in pdf.pages:
            pdf_content += page.extract_text()
            pdf_content += "\n"

    return pdf_content
    # Handling Errors

# Function that will take minutes played from the game summary
def extract_time_played(pdf_file, player_stats):
    try:
        with pdfplumber.open(pdf_file) as pdf:
            # Use summary page to extract minutes played
            game_summary = pdf.pages[0].extract_text()
           
            # Run through first four columns of chart; number, name, start/no start, minutes played
            for line in game_summary.splitlines():
                # Skip lines that don't start with a player's number
                if not re.match(r"(\d+)\s+([A-Z]+,[A-Z]+)\s+(\*|\s)\s+(\d+)", line):
                    continue
                
                match = re.search(r"(\d+)\s+([A-Z]+,[A-Z]+)\s+(\*|\s)\s+(\d+)", line)
               
                # Match minutes to player
                if match:
                    player_number, player_name, _, minutes = match.groups()
                else:
                    print(f"Line did not match {line}")
                # Make sure our important variables are integers
                player_number = int(player_number)
                minutes = int(minutes)

                # Update time played in player stats dictionary
                if player_number and player_name in player_stats:
                    player_stats[player_number]["time_played"] = minutes
        return player_stats

    # Exceptions !
    except Exception as e:
        print(f"An error occurred: {e}")


# Function to determine if UNH is Home or Away
def home_or_away(game_log):
    pdf_content = extract_PDF_text(game_log)
    for line in pdf_content.splitlines():
        # Check if UNH is Visiting Team
        if "VISITORS: New Hampshire" in line:
            return False
        # Check if UNH is Home Team 
        elif "HOME TEAM: New Hampshire" in line:
            return True     

# Function that will filter plays into UNH plays or opponent plays and handle split lines
def parse_play_by_play(game_log):
    # Determine if UNH is at home or away
    unh_home = home_or_away(game_log)
   
    # Going through our PDF line by line and pulling out the plays we want"
    pdf_content = extract_PDF_text(game_log)

    plays = []   # Storing all the plays here so we can differentiate later
    unh_plays = []   # Storing our plays here
    opponent_plays = []   # Storing opponent team's plays here
    buffer = ""

    for line in pdf_content.splitlines():
        # This section is dedicated to handling play lines that are split by a line break
        # Take away leading/trailing whitespaces
        line = line.strip()
        # Add subsequent line if buffer is occupied
        if buffer: 
            buffer += " " + line
        # If there is a cut off line, add it to the buffer
        if re.search(r"\([^)]*$", line):
            buffer += line
        # Add subsequent line if buffer is occupied
        # Home team plays will have time stamps halfway through the play
        home_play =  re.match(r"(.+)((\d{2}:\d{2}|--)\s+(\d+-\d+ (H|V) \d+)) (.+)", buffer)
        # Away team plays will end in with time stamps(may not need reformatting)
        away_play = re.match(r"(.+)((\d{2}:\d{2}|--)\s+(\d+-\d+ (H|V) \d+))$", buffer)
        # Fix Home team plays
        if home_play:
            # Extract time, score, and the split parts of the play
            scoreboard = home_play.group(2)
            play_start = home_play.group(1)
            play_end = home_play.groups(6)
            # Correct play formatting for Home team plays (Timestamp on left)
            buffer = (f"{scoreboard} {play_start} {play_end}")

            # Fix Away team plays (These are correct but just need removed linebreaks)
        elif away_play:
            # Extract the time and 
            play = away_play.group(1)
            scoreboard = away_play.group(2)
            # Correct play formatting for Away team plays (Timestamp on right)
            buffer = (f"{play} {scoreboard}")
        
        # If we have a buffer, use the fixed line (buffer), not the broken one
        buffer_check = buffer if buffer else line

        if unh_home:
            # If UNH is Home, their plays start with a time stamp (right side of PDF)
            unh_paired_plays = re.match(r'^(\d{2}:\d{2}|--)\s+(.*)', buffer_check)
            # Opponent's plays end with a time stamp (left side of PDF)
            opp_paired_plays = re.match(r'^(?!\d{2}:\d{2}|--)(.*?)\s+(\d{2}:\d{2}|--)', buffer_check)
            if unh_paired_plays:
                # Group UNH's plays and times for Home games
                unh_time, unh_play = unh_paired_plays.groups()
                # Combine these to get our full play
                unh_full_play = (f"{unh_time} {unh_play}")
                # Add these pairs to our lists of plays
                plays.append(unh_full_play)
                unh_plays.append(unh_full_play)
                # Reset our buffer after processing a full play
                buffer = ""
            if opp_paired_plays:
                # Group opponent's plays and times for Home games 
                opp_play, opp_time = opp_paired_plays.groups()
                # Combine these to get our full play
                opp_full_play = (f"{opp_play} {opp_time}")
                # Add these pairs to our lists of plays
                plays.append(opp_full_play)
                opponent_plays.append(opp_full_play)
                # Reset our buffer after processing a full play
                buffer = ""
        # UNH is Away
        else:          
            # UNH's plays end with a time stamp (left side of PDF)
            unh_paired_plays = re.match(r'(?s)^(?!\d{2}:\d{2}|--)(.*?)\s+(\d{2}:\d{2}|--)', buffer_check)
            # Opponent's plays start with a time stamp (right side of PDF)
            opp_paired_plays = re.match(r'^(\d{2}:\d{2}|--)\s+(.*)', buffer_check)
            if unh_paired_plays:
                # Group UNH's plays and times for Away games
                unh_play, unh_time = unh_paired_plays.groups()
                # Combine these to get our full play
                unh_full_play = (f"{unh_play} {unh_time}")
                # Add these pairs to our lists of plays
                plays.append(unh_full_play)
                unh_plays.append(unh_full_play)
                # Reset our buffer after processing a full play
                buffer = ""
            if opp_paired_plays:
                # Group opponent's plays and times for Home games
                opp_time, opp_play = opp_paired_plays.groups()
                # Combine these to get our full play
                opp_full_play = (f"{opp_time} {opp_play}")
                # Add these pairs to our lists of plays
                plays.append(opp_full_play)
                opponent_plays.append(opp_full_play)
                # Reset our buffer after processing a full play
                buffer = ""
    # Writing pdf_content into a text file (debugging/reference)
    with open("game_log.txt", "w") as file:
        file.write("\n".join(plays))
    # print(plays)
    # print(f"UNH plays: {unh_plays}")
    # print(f"Opponent plays: {opponent_plays}")
    return plays, unh_plays, opponent_plays


# Function that will gather the starting lineup
def starting_lineup(player_stats):
    starting_lineup = []
    print("Please enter UNH's Starting Five")
    while len(starting_lineup) < 5:
        try:
            # Ask for player numbers
            player_number = input(f"Player {len(starting_lineup) + 1}'s Number: ")
            # Match to our roster
            if player_number in player_stats:
                starting_lineup.append(player_number)
            # Handle repeated number
            elif player_number in starting_lineup:
                print(f"{player_number} is already in the Starting Lineup.")
            # Handle number not on roster
            elif player_number not in player_stats:
                print(f"{player_number} is not on the roster.")
        # Errors?!        
        except Exception as e:
            print(f"Error: {e}")
    return starting_lineup

 # Function that will handle substitutions
def substitution(play, current_lineup, player_stats):
    # Regex for substitutions
    substitution = re.search(r"SUB (IN|OUT) by ([A-Z]+.+,[A-Z]+)", play)
    if substitution:
        # Match sub in/out and player names
        action, player_name = substitution.groups()
        # Initialize with None
        player_number = None

        # Match players name and number for subs
        for number, stats in player_stats.items():
            if stats["name"] == player_name:
                player_number = number
                break
        
        # Subbing in and out of current lineup
        if player_number:
            # Sub player out
            if action == "OUT" and player_number in current_lineup:
                    current_lineup.remove(player_number)
            # Sub player in
            elif action == "IN" and player_number not in current_lineup:
                    current_lineup.append(player_number)
            # Handle errors
            else:
                print(f"WARNING: Invalid substitution for {player_number} - Action: {action}, Lineup: {current_lineup}")
    return current_lineup
            


def process_stats(player_stats, current_lineup, plays, unh_plays, opponent_plays, team_stats):
    # Here we use regex compilation to create patterns that match with play outcomes
    FGM_2 = re.compile(r"GOOD (LAYUP|JUMPER|DUNK|TIPIN).*", re.IGNORECASE)
    FGm_2 = re.compile(r"MISS (LAYUP|JUMPER|DUNK|TIPIN).*", re.IGNORECASE)
    FGM_3 = re.compile(r"GOOD 3PTR.*", re.IGNORECASE)
    FGm_3 = re.compile(r"MISS 3PTR.*", re.IGNORECASE)
    FTM = re.compile(r"GOOD FT.*", re.IGNORECASE)
    FTm = re.compile(r"MISS FT.*", re.IGNORECASE)
    OREB = re.compile(r"REBOUND OFF.*", re.IGNORECASE)
    DREB = re.compile(r"REBOUND DEF.*", re.IGNORECASE)
    AST = re.compile(r"ASSIST.*", re.IGNORECASE)
    STL = re.compile(r"STEAL.*", re.IGNORECASE)
    BLK = re.compile(r"BLOCK.*", re.IGNORECASE)
    TO = re.compile(r"TURNOVER.*", re.IGNORECASE)
    # Start to filter through all of the game's plays
    for index, play in enumerate(plays):
        # Handle the different possible outcomes for UNH's plays (made 2, made 3, rebound, turnover, etc)
        if play in unh_plays:
            # Call on our substitution function to dynamically update the lineup
            if re.search(r"SUB (IN|OUT) by ([A-Z]+.+,[A-Z]+)", play):
                current_lineup = substitution(play, current_lineup, player_stats)
                continue
            # 2-pt Field Goal Made
            if FGM_2.search(play):
                for player in current_lineup:
                    player_stats[player]["+/-"] += 2
                team_stats["UNH"]["2FGM"] += 1
                score["UNH"] += 2
            # 2-pt Field Goal Missed
            if FGm_2.search(play):
                team_stats["UNH"]["2FGm"] += 1
            # 3-pt Field Goal Made
            if FGM_3.search(play):
                for player in current_lineup:
                    player_stats[player]["+/-"] += 3
                team_stats["UNH"]["3FGM"] += 1
                score["UNH"] += 3
            # 3-pt Field Goal Missed
            if FGm_3.search(play):
                team_stats["UNH"]["3FGm"] += 1
            # Free Throw Made
            if FTM.search(play):
                for player in current_lineup:
                    player_stats[player]["+/-"] += 1
                team_stats["UNH"]["FTM"] += 1
                score["UNH"] += 1
            # Free Throw Missed
            if FTm.search(play):
                team_stats["UNH"]["FTm"] += 1
            # Offensive Rebound
            if OREB.search(play):
                for player in current_lineup:
                    player_stats[player]["rebound_margin"] += 1
                team_stats["UNH"]["OREB"] += 1
            # Defensive Rebound
            if DREB.search(play):
                for player in current_lineup:
                    player_stats[player]["rebound_margin"] += 1
                team_stats["UNH"]["DREB"] += 1
            # Assist
            if AST.search(play):
                for player in current_lineup:
                    player_stats[player]["assist_margin"] += 1
                team_stats["UNH"]["AST"] += 1
            # Steal
            if STL.search(play):
                team_stats["UNH"]["STL"] += 1
            # Block
            if BLK.search(play):
                team_stats["UNH"]["BLK"] += 1
            # Turnover 
            if TO.search(play):
                for player in current_lineup:
                    player_stats[player]["turnover_margin"] += 1
                team_stats["UNH"]["TO"] += 1
        # Handle the different possible outcomes for Opponents' plays (made 2, made 3, rebound, turnover, etc)
        elif play in opponent_plays: 
            # 2-pt Field Goal Made
            if FGM_2.search(play):
                for player in current_lineup:
                    player_stats[player]["+/-"] -= 2
                team_stats["Opponent"]["2FGM"] += 1
                score["Opponent"] += 2
            # 2-pt Field Goal Missed
            if FGm_2.search(play):
                team_stats["Opponent"]["2FGm"] += 1
            # 3-pt Field Goal Made
            if FGM_3.search(play):
                for player in current_lineup:
                    player_stats[player]["+/-"] -= 3
                team_stats["Opponent"]["3FGM"] += 1
                score["Opponent"] += 3
            # 3-pt Field Goal Missed
            if FGm_3.search(play):
                team_stats["Opponent"]["3FGm"] += 1
            # Free Throw Made
            if FTM.search(play):
                for player in current_lineup:
                    player_stats[player]["+/-"] -+ 1
                team_stats["Opponent"]["FTM"] += 1
                score["Opponent"] +=1
            # Free Throw Missed
            if FTm.search(play):
                team_stats["Opponent"]["FTm"] += 1
            # Offensive Rebound
            if OREB.search(play):
                for player in current_lineup:
                    player_stats[player]["rebound_margin"] -= 1
                team_stats["Opponent"]["OREB"] += 1
            # Defensive Rebound
            if DREB.search(play):
                for player in current_lineup:
                    player_stats[player]["rebound_margin"] -= 1
                team_stats["Opponent"]["DREB"] += 1
            # Assist
            if AST.search(play):
                for player in current_lineup:
                    player_stats[player]["assist_margin"] -= 1
                team_stats["Opponent"]["AST"] += 1
            # Steal
            if STL.search(play):
                team_stats["Opponent"]["STL"] += 1
            # Blcok
            if BLK.search(play):
                team_stats["Opponent"]["BLK"] += 1
            # Turnover
            if TO.search(play):
                for player in current_lineup:
                    player_stats[player]["turnover_margin"] -= 1
                team_stats["Opponent"]["TO"] += 1

def display_results(team_stats, player_stats, score):
    print()
    print(f"Score: {score}") # Bold this!
    print("=" * 130)
    print("UNH Team Stats:")
    print(team_stats["UNH"])
    print("=" * 130)
    print("Opponent Team Stats:")
    print(team_stats["Opponent"])
    print("=" * 130 + "/n")
    print("UNH Player Stats:")
    for player, stats in player_stats.items():
        print(f"{stats["name"]}:")
        for stat, value in stats.items():
            if stat != "name":
                print(f" {stat}: {value}")
        print()
    print("=" * 40)

# Our main if to run the program 
if __name__ == '__main__':
    filename = str(input("Enter the file name: "))

    # Get path for current season folder
    script_directory = os.path.dirname(os.path.abspath(__file__))
    # Combine folder path with filename
    game_log = os.path.join(script_directory, filename)

    # Set the starting lineup
    current_lineup = starting_lineup(player_stats)
    print(f"Starting Lineup: {current_lineup}")

    # Note: Time played extraction currently does not work
    # grab_time_played(game_log, player_stats)

    plays, unh_plays, opponent_plays = parse_play_by_play(game_log)
    print(f"Plays to process (total {len(plays)})")

    process_stats(player_stats, current_lineup, plays, unh_plays, opponent_plays, team_stats)

# Final printout
display_results(team_stats, player_stats, score)