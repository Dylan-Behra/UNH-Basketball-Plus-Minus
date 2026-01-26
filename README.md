# UNH Men's Basketball +/- Tracker

## Overview
This project is a python-based analytical tool developed for the UNH Men's Basketball team. It parses offcial NCAA PDF game logs (including play-by-play) to calculate advanced player differentials when on the court.

Specifically, this tool parses play-by-play text to generate:
* **Plus/Minus (+/-):** Point differential for the team while a specific player is on the court.
* **Differential Stats:** Rebounds, Assists, and Turnover margins for the team with a specific player on court.
* **Lineup Analysis:** Tracks substitutions and current on-court lineups dynamically.

## Project Structure
* `2024-25/` & `2025-26/`: Folders containing season-specific scripts and game logs.
* `Plus_Minus_****-**.py`: The core Python scripts utilizing `pdfplumber` and `regex` to parse the play-by-play data.

## Requirements
* **Python 3.x**
* **pdfplumber:** For extracting raw text from PDF game logs.
* **RegEx (re):** For pattern matching play-by-play events (Field Goals, Free Throws, Substitutions, etc...).

## Usage
1. **Install dependencies:**
```bash
pip -r install requirements.txt
```

2. **Run the script for the season of choice:**
```bash
python 2025-26/Plus_Minus_2025-26.py
```

3. **Enter the filename** (e.g., `12-06-2025 vs BU.pdf`) and enter the starting lineup's numbers when prompted.

## Sample Output
The game log against Boston University (12/06/2025) generates the following differentials report (first two player entries):

```text
Score: {'UNH': 88, 'Opponent': 82}
==================================================================================================================================
UNH Team Stats:
{'2FGM': 26, '2FGm': 16, '3FGM': 7, '3FGm': 16, 'FTM': 15, 'FTm': 14, 'OREB': 13, 'DREB': 33, 'AST': 5, 'STL': 5, 'BLK': 4, 'TO': 10}
==================================================================================================================================
Opponent Team Stats:
{'2FGM': 14, '2FGm': 21, '3FGM': 13, '3FGm': 14, 'FTM': 15, 'FTm': 12, 'OREB': 10, 'DREB': 27, 'AST': 12, 'STL': 4, 'BLK': 4, 'TO': 13}
==================================================================================================================================
UNH Player Stats:
BIKE,TYLER:
 time_played: 0
 +/-: -6
 rebound_margin: -4
 assist_margin: -5
 turnover_margin: 0

GRAHAM,JACK:
 time_played: 0
 +/-: 28
 rebound_margin: 6
 assist_margin: -3
 turnover_margin: -3
```

## Coaching Summaries
The application of this project is to provide the coaching staff with excel summaries such as the following (result of `12-06-2025 vs BU.pdf`):

![Coach Summary Report](visuals/coach_summary_example.png)

 ## Future Improvements 
 * Automate starting lineup extraction
 * Enable playing time extraction
 * Add 2-man, 3-man, and 4-man lineup logic to generate team chemistry insights
 * Move roster dictionaries to a separate file to avoid hardcoded rosters
 * Export results to CSV/Excel automatically