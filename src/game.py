import random
from src.utils import print_header, get_choice

def get_valid_guess(prompt: str, min_val: int, max_val: int) -> int:
    """Ensures user inputs an integer strictly within the active difficulty range."""
    while True:
        try:
            guess = int(input(prompt).strip())
            if min_val <= guess <= max_val:
                return guess
            print(f"[-] Out of bounds! Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("[-] Invalid input. Please enter a valid whole number.")

def run():
    # Session state tracking for high scores (survives game replays until returning to main menu)
    best_score = None
    
    # Core Difficulty Matrix mapping configurations
    difficulty_config = {
        "1": {"name": "Easy", "max": 10},
        "2": {"name": "Medium", "max": 50},
        "3": {"name": "Hard", "max": 100}
    }

    while True:
        print_header("PROJECT 2: NUMBER GUESSING GAME")
        
        # Display session leaderboards
        if best_score is not None:
            print(f"🏆 Current Session Best Score: {best_score} attempts")
            print("-" * 50)
            
        print("Select Difficulty Level:")
        print("1. Easy   (Range: 1 to 10)")
        print("2. Medium (Range: 1 to 50)")
        print("3. Hard   (Range: 1 to 100)")
        print("4. Return to Master Dashboard")
        print("-" * 50)
        
        menu_choice = get_choice("Select an option (1-4): ", ["1", "2", "3", "4"])
        
        if menu_choice == "4":
            break  # Graceful teardown back to main.py router
            
        # Extract targeted game configuration variables
        selected_tier = difficulty_config[menu_choice]
        min_range = 1
        max_range = selected_tier["max"]
        
        # System state configuration init
        secret_number = random.randint(min_range, max_range)
        attempts = 0
        game_resolved = False
        
        print_header(f"GAME START: {selected_tier['name'].upper()} MODE")
        print(f"I have secretively chosen a target number between {min_range} and {max_range}.")
        print("Can you break the system logic? Let's begin.\n")
        
        # Active match execution loop
        while not game_resolved:
            attempts += 1
            user_guess = get_valid_guess(f"[Attempt {attempts}] Enter your guess: ", min_range, max_range)
            
            if user_guess < secret_number:
                print("🔼 HINT: Higher! Try a larger number.\n")
            elif user_guess > secret_number:
                print("🔽 HINT: Lower! Try a smaller number.\n")
            else:
                print("=" * 50)
                print(f"🎉 CONGRATULATIONS! You guessed it in {attempts} attempts.")
                print("=" * 50)
                
                # Update high-score buffer state
                if best_score is None or attempts < best_score:
                    print("🔥 NEW SESSION RECORD SECURED!")
                    best_score = attempts
                    
                game_resolved = True
                
        input("\nPress Enter to return to the Game Menu...")