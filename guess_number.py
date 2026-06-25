import random

print("""Welcome to the Number Guessing Game!
I'm thinking of a number between 1 and 100.
You have 5 chances to guess the correct number.""")
print("===========================================")

number = random.randint(1, 100)
chance = 5

while chance > 0:
    print(f"You have {chance} chances left")
    guess = int(input("Enter your guess: "))

    if guess == number:
        print("🎉 You Win! The number was", number)
        break
    elif guess < number:
        print("Too small!")
        chance -= 1
    elif guess > number:
        print("Too big!")
        chance -= 1

    if chance == 0:
        print("You Lose! The number was", number)