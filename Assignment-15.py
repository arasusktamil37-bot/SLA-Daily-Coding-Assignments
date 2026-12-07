#1. Math Module – Calculator
import math

num = float(input("Enter a number: "))

print("Square Root:", math.sqrt(num))
print("Factorial:", math.factorial(int(num)))
print("Ceiling Value:", math.ceil(num))
print("Floor Value:", math.floor(num))

#2. Random Module – Number Guessing
import random

num = random.randint(1, 50)

while True:
    guess = int(input("Guess the number: "))

    if guess > num:
        print("Too High")
    elif guess < num:
        print("Too Low")
    else:
        print("Correct! You guessed the number.")
        break

  #3. DateTime Module – Age Calculator
  from datetime import date, datetime

dob = input("Enter your date of birth (DD-MM-YYYY): ")

dob = datetime.strptime(dob, "%d-%m-%Y").date()

today = date.today()

age = today.year - dob.year

if (today.month, today.day) < (dob.month, dob.day):
    age -= 1

print("Date of Birth:", dob)
print("Your Age:", age, "years")
