import random

print("===== Number Guessing Game =====")

print("Choose your difficulty:")
print("1. Easy")
print("2. Medium")
print("3. Hard")

level = int(input("Enter your choice: "))

if level == 1:
    max_number = 50
    max_attempts = 6
    print("You selected Easy mode!")

elif level == 2:
    max_number = 100
    max_attempts = 5
    print("You selected Medium mode!")

elif level == 3:
    max_number = 200
    max_attempts = 3
    print("You selected Hard mode!")

else:
    print("Invalid choice!")
    exit()

secret_number = random.randint(1, max_number)

attempts = 0

print("Guess a number between 1 and", max_number)
print("You have", max_attempts, "attempts.")

while attempts < max_attempts:

    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess < secret_number:
        print("Too low! Go higher.")

    elif guess > secret_number:
        print("Too high! Go lower.")

    else:
        print("Congratulations! You won!")
        print("You guessed the number in", attempts, "attempts.")
        break

    remaining = max_attempts - attempts
    print("Attempts remaining:", remaining)

if attempts == max_attempts and guess != secret_number:
    print("Game Over!")
    print("The secret number was:", secret_number)
