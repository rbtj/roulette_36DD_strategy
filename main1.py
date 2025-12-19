# -*- coding: utf-8 -*-
"""
Created on Tue Dec  9 00:26:53 2025

@author: raghu
"""

import random

def play_36dd_strategy(starting_bankroll, base_bet, max_spins, chosen_dozen='1st'):
    """
    Simulates the 36DD (Dozen D'Alembert) Roulette Strategy.
    
    Args:
    starting_bankroll (int): Total money to start with.
    base_bet (int): The initial bet amount (usually 1 unit).
    max_spins (int): Safety limit for number of spins to simulate.
    chosen_dozen (str): '1st' (1-12), '2nd' (13-24), or '3rd' (25-36).
    """
    max_br=-9999
    min_br=9999
    bankroll = starting_bankroll
    current_bet = base_bet
    
    # Define winning numbers for each dozen
    dozens = {
        '1st': range(1, 13),
        '2nd': range(13, 25),
        '3rd': range(25, 37)
    }
    
    winning_numbers = dozens.get(chosen_dozen)
    if not winning_numbers:
        print("Invalid dozen selected. Choose '1st', '2nd', or '3rd'.")
        return

    print(f"--- Starting Simulation: {chosen_dozen} Dozen ---")
    print(f"Start Bankroll: {bankroll}, Start Bet: {current_bet}")
    print("-" * 40)

    for spin in range(1, max_spins + 1):
        # Check if we can afford the bet
        if bankroll < current_bet:
            print(f"Spin {spin}: Not enough money to place bet of {current_bet}. Game Over.")
            break
        
        # Place the bet
        bankroll -= current_bet
        
        # Spin the wheel (0 to 36)
        # Note: 0 is always a loss for dozens
        result_number = random.randint(0, 36)
        
        # Check Win/Loss
        if result_number in winning_numbers:
            # Win on Dozen pays 2:1. You get your bet back + 2x bet profit.
            # Total return = 3 * bet (your original stake + winnings)
            winnings = current_bet * 3
            bankroll += winnings
            result = "WIN "
            
            # Rule: Decrease bet by 1 unit after a win
            if current_bet > base_bet:
                current_bet -= 1
            else:
                current_bet = base_bet # Floor is the base bet
                
        else:
            result = "LOSE"
            # Rule: Increase bet by 1 unit after a loss
            current_bet += 1
        
        if(bankroll>max_br): max_br=bankroll
        if(bankroll<min_br): min_br=bankroll
        
        
        print(f"Spin {spin}: Number {result_number} -> {result} | New Bankroll: {bankroll} | Next Bet: {current_bet} | minmax: {min_br} {max_br} ")

        if bankroll <= 0:
            print("--- BUSTED (Bankroll hit 0) ---")
            break

    print("-" * 40)
    print(f"Final Bankroll: {bankroll}")
    print(f"Net Profit/Loss: {bankroll - starting_bankroll}")

# --- Run the Example ---
# You can change these numbers to test different scenarios
# Example: 10 Euro bankroll, 1 Euro base bet, max 20 spins
play_36dd_strategy(starting_bankroll=500, base_bet=1, max_spins=100, chosen_dozen='2nd')
