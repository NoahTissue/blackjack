# Simple Blackjack Game in Python

This is a simple, text-based implementation of the card game Blackjack (also known as 21), written in Python. The player competes against an automated dealer. This project was created by Noah Tissue.

## Features

* **Classic Blackjack Rules**: Hit or stand to get your hand as close to 21 as possible without going over.
* **Automated Dealer**: The dealer's hand is automatically generated between 16 and 26.
* **Game Statistics**: The program tracks the number of player wins, dealer wins, and ties across multiple games.
* **Win Percentage**: Calculates and displays the player's win percentage.
* **Menu-Driven Interface**: A simple command-line menu allows the player to make choices.

## How to Run the Game

1.  Make sure you have both `P1.py` and `p1_random.py` in the same directory.
2.  Run the main game file from your terminal:
    ```bash
    python P1.py
    ```
3.  Follow the on-screen prompts to play.

## Game Menu Options

During your turn, you will be presented with the following choices:

1.  **Get another card**: Deals another card to your hand. If your hand exceeds 21, you lose the round automatically. If you hit exactly 21, you win.
2.  **Hold hand**: Ends your turn and starts the dealer's turn. The winner is then determined by comparing your hand to the dealer's.
3.  **Print statistics**: Shows the current game stats, including win/loss counts and win percentage.
4.  **Exit**: Terminates the program.
