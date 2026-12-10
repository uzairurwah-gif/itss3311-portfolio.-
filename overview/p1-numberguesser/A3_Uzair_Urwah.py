# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 3: Guess the Secret Number
# Student Name: Urwah Uzair
# Date: 09/14/2026
# File: guess_secret_number.py
#
# Description:
# Player keeps guessing a secret number until correct.
# Reports too high/too low after each guess, and the
# total number of attempts once they succeed.
# Uses: variables, input(), int(), while loop, if/elif/else
# =========================================================

# Store the secret number in a variable (pick any integer 1-100)
secret = 30

# TODO: Create a counter variable to track attempts, starting at 0
attempts = 0

# TODO: Ask the user for their first guess
# TODO: Convert the result to an integer using int()
guess = int(input("\nTry to guess what the secret number is: "))

# TODO: Write a while loop that continues as long as
# the guess does not match the secret number
while guess != secret:
    # TODO: Increment the counter by 1
    attempts += 1

    # TODO: Compare the guess to the secret number
    # Print "Too low." if the guess is less than the secret
    # Print "Too high." if the guess is greater than the secret
    if guess < secret:
        print("\nToo low.\n")
    else:
        print("\nToo high.\n")

    # TODO: Ask for a new guess and convert it to an integer
    guess = int(input("Why don't you take another shot at it. Try again: "))

# TODO: Increment the counter one final time for the winning guess
if guess==secret:
    attempts += 1

# TODO: Print a message that includes the total attempt count
# Example: print("You got it! It took you", attempts, "attempts.")
print("You got it! It took you", attempts, "attempts.\n")
