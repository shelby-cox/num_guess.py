# Author: Shelby Cox
# GitHub username: shelby-cox
# Date: 04/15/2026
# Description: This program lets a user guess a number and reports if their guess is
# too high or low until they guess correctly, then prints how many tries it took.

target = int(input("Enter the integer for the player to guess.\n"))

guess = int(input("Enter your guess.\n"))
count = 1

while guess != target:
    if guess > target:
        guess = int(input("Too high - try again:\n"))
    else:
        guess = int(input("Too low - try again:\n"))
    count += 1

if count == 1:
    print("You guessed it in 1 try.")
else:
    print("You guessed it in", count, "tries.")