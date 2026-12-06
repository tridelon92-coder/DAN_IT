import random

# Number of attempts
attempts = 5


def game(number, attempt=1):
    # When the number of attempts is used up, we show the correct number
    if attempt > attempts:
        print("Sorry, you've run out of attempts, The correct number was: ",{number})
        return
    
    guess = input(f"Attempt {attempt}/5 - Enter your number: ")
    
    # Error handling for value input
    try:
        guess = int(guess)
    except ValueError:
        print("Please enter a valid number.")
        return game(number, attempt)
    
    if guess < 1 or guess > 100:
        print("Enter the number between 1 and 100.")
        return game(number, attempt)
    
    # Using Lambda functions to check if a guessed number is right or wrong and to give hints
    check_guess = lambda x, y:"Correct" if x == y else ("Too low" if x < y else "Too high")
    results = check_guess(guess, number)

    if results == "Correct":
        print("Congratulations! You guessed the right number.")
        return
    if results == "Too low":
        print("Too low, try a higher number.")
    if results == "Too high":
        print("Too high, try a lower number.")
    # When entering a number, we add one attempt regardless of the result until the maximum number of attempts is reached
    game(number, attempt + 1)

# Create a random  number
random_number = random.randint(1, 100)

game(random_number)