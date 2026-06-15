"""
🎲 Python Number Guessing Game — With Difficulty Levels
Built by Beginnersly.com | https://www.beginnersly.com/python/number-guessing-game

Features:
- 3 difficulty levels (Easy/Medium/Hard)
- Smart hints (way too high/low)
- Score system based on attempts
- High score tracking
- Win/loss statistics
"""

import random


def get_difficulty():
    """Let user choose difficulty level."""
    
    print("\n🎮 Choose Difficulty:")
    print("  1. Easy   (1-50,  10 attempts)")
    print("  2. Medium (1-100,  7 attempts)")
    print("  3. Hard   (1-200,  5 attempts)")
    
    while True:
        choice = input("\nEnter choice (1-3): ").strip()
        if choice == "1":
            return 50, 10, "Easy"
        elif choice == "2":
            return 100, 7, "Medium"
        elif choice == "3":
            return 200, 5, "Hard"
        else:
            print("❌ Please enter 1, 2, or 3.")


def play_round(max_number, max_attempts, difficulty):
    """Play one round of the guessing game."""
    
    secret = random.randint(1, max_number)
    attempts = 0
    
    print(f"\n🎯 I'm thinking of a number between 1 and {max_number}.")
    print(f"📊 Difficulty: {difficulty} | Attempts: {max_attempts}")
    print("-" * 40)
    
    while attempts < max_attempts:
        remaining = max_attempts - attempts
        
        try:
            guess = int(input(f"\n[{remaining} left] Your guess: "))
        except ValueError:
            print("❌ Please enter a valid number!")
            continue
        
        attempts += 1
        
        if guess == secret:
            print(f"\n🎉 CORRECT! The number was {secret}!")
            print(f"✅ You got it in {attempts} attempt(s)!")
            
            # Bonus points for fewer attempts
            score = max(0, (max_attempts - attempts + 1) * 10)
            print(f"🏆 Score: {score} points")
            return score
        
        elif guess < secret:
            diff = secret - guess
            if diff > max_number // 4:
                print("📈 Way too LOW! Go much higher.")
            else:
                print("📈 Too low. Go higher!")
        
        else:
            diff = guess - secret
            if diff > max_number // 4:
                print("📉 Way too HIGH! Go much lower.")
            else:
                print("📉 Too high. Go lower!")
    
    print(f"\n💀 Game Over! The number was {secret}.")
    return 0


def main():
    """Main game loop with high score tracking."""
    
    print("\n" + "=" * 50)
    print("  🎲 NUMBER GUESSING GAME")
    print("  Beginnersly.com — Python Projects")
    print("=" * 50)
    
    high_score = 0
    total_games = 0
    total_wins = 0
    
    while True:
        max_number, max_attempts, difficulty = get_difficulty()
        score = play_round(max_number, max_attempts, difficulty)
        
        total_games += 1
        if score > 0:
            total_wins += 1
        if score > high_score:
            high_score = score
            print(f"🌟 NEW HIGH SCORE: {high_score}!")
        
        # Stats
        win_rate = (total_wins / total_games) * 100
        print(f"\n📊 Stats: {total_wins}/{total_games} wins ({win_rate:.0f}%) | High Score: {high_score}")
        
        # Play again?
        again = input("\n🔄 Play again? (y/n): ").lower()
        if again != 'y':
            print(f"\n👋 Thanks for playing! Final High Score: {high_score}")
            break


if __name__ == "__main__":
    main()
