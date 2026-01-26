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

## Technologies used
* **Python 3.x**
* **pdfplumber:** For extracting raw text from PDF game logs.
* **RegEx (re):** For pattern matching play-by-play events (Field Goals, Free Throws, Substitutions, etc...).




 ## Future Improvements 
 * Automate starting lineup extraction
 * Enable playing time extraction
 * Add 2-man, 3-man, and 4-man lineup logic to generate team chemistry insights
 * Move roster dictionaries to a separate file to avoid hardcoded rosters
 * Export results to CSV/Excel automatically