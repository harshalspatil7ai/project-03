import random

print("=== User vs Computer Guess Game ===")

user_number = int(input("Enter your secret number (1-100): "))
comp_number = random.randint(1, 100)

low = 1
high = 100

user_guesses = 0
comp_guesses = 0

while True:

    # 🔹 User turn
    user_input = int(input("\nGuess Computer's number: "))
    user_guesses += 1

    if user_input == comp_number:
        print(f"🎉 You guessed computer's number {comp_number} in {user_guesses} attempts!")
        break
    elif user_input > comp_number:
        print("📉 Lower number please")
    else:
        print("📈 Higher number please")

    # 🔹 Computer turn (always execute)
    comp_guess = (low + high) // 2
    print(f"\n🤖 Computer guesses: {comp_guess}")
    comp_guesses += 1

    if comp_guess == user_number:
        print(f"🤖 Computer guessed your number {user_number} in {comp_guesses} attempts!")
        break
    elif comp_guess > user_number:
        print("Computer: Lower")
        high = comp_guess - 1
    else:
        print("Computer: Higher")
        low = comp_guess + 1