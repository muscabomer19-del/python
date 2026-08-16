import random

def play_game():
    print("=" * 40)
    print("🎮 NUMBER GUESSING GAME 🎮")
    print("=" * 40)

    difficulties = {
        "1": ("Easy", 1, 50, 10),
        "2": ("Medium", 1, 100, 7),
        "3": ("Hard", 1, 200, 5)
    }

    print("\nChoose a difficulty:")
    print("1. Easy (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard (1-200, 5 attempts)")

    choice = input("\nEnter choice (1-3): ")

    if choice not in difficulties:
        print("Invalid choice. Starting Medium mode.")
        choice = "2"

    name, low, high, attempts = difficulties[choice]
    secret = random.randint(low, high)

    print(f"\n{name} mode selected!")
    print(f"I'm thinking of a number between {low} and {high}.")

    for attempt in range(1, attempts + 1):
        try:
            guess = int(input(f"\nAttempt {attempt}/{attempts}: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess == secret:
            score = (attempts - attempt + 1) * 100
            print("\n🎉 Correct! You win!")
            print(f"Score: {score}")
            return

        if guess < secret:
            print("📈 Too low!")
        else:
            print("📉 Too high!")

        if abs(guess - secret) <= 5:
            print("🔥 Very close!")

    print("\n💀 Game Over!")
    print(f"The number was {secret}")

def main():
    while True:
        play_game()

        again = input("\nPlay again? (y/n): ").lower()
        if again != "y":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()