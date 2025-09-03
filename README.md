# Alquerque & Fanorona – Board Game with AI

## Overview
This project was developed as part of a university seminar.  
It implements the board games **Alquerque** and **Fanorona** with two game modes:

- **Player vs. Player** on the same computer  
- **Player vs. AI** with two different AI opponents:
  - **Random Move AI** – selects random moves (baseline, very weak)  
  - **Monte Carlo Tree Search (MCTS) AI** – a strong, heuristic AI that evaluates moves through simulations

---

## Features
- Two fully implemented board games (including rules and logic)  
- Graphical user interface with multiple views (main menu, game screen, etc.)  
- Player-vs-Player and Player-vs-AI modes  
- Two types of AI opponents: Random and MCTS  
- Modular code structure (each functionality encapsulated in separate files)  

---

## Project Structure
Main files of the project:

- `main.py` → Entry point, starts the application  
- `application.py` → Controls game logic and connects components  
- `alquerque.py` → Game logic for Alquerque  
- `fanorona.py` → Game logic for Fanorona  
- `ai.py` → AI implementations (Random and MCTS, including helper functions)  
- `utils.py` → Utility functions (drawing, board state calculations, etc.)  
- `view.py` → GUI views (different windows, menus, layouts)  
- `button.py`, `text.py` → GUI elements (buttons, text rendering)  
- `player.py` → Player class  

---

## Installation & Usage
1. Clone the repository:
   `git clone https://github.com/jalbersdoerfer/alquerque-fanorona.git`
2. Set up a virtual environment and install dependencies:
   `python -m venv venv`
   `source venv/bin/activate  # Linux/Mac`
   `venv\Scripts\activate     # Windows`
   `pip install -r requirements.txt`
3. Run the application:
   `python main.py`

---

## Example Screenshots
Main Menu
![Main Menu](pictures/menu.png)

Game Mode
![Game Mode](pictures/game_mode.png)

Alquerque Gameplay
![Alquerque](pictures/alq_gameplay.png)

Fanorona Gameplay
![Fanorona](pictures/fan_gameplay.png)

MCTS-Winning
![MCTS Winning](pictures/fan_winning.png)




