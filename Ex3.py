# Ex3.py
import random

random_num = random.randint(10, 20)
guess = int(input("guess a number between 10 and 20："))

if guess == random_num:
    print("congratulation")
