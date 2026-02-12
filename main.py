"""
Python Learning Journey: My First Project - Number Guessing Game
Author: @VoltPy
Date: February 2026

Description:
This is the very first application I developed while learning Python. 
I created this project to practice error handling (try-except), 
input validation, and maintaining a clean terminal interface.
"""
import random
import time
import os

#Put the code in a loop to run continuously.
while True:
	target_number = (random.randint(1, 10))
	attempts_left = 3
	user_guess = []

#Continue the loop until the Attempts Left value becomes 0.
	while attempts_left > 0:
		print(f"[Number Guessing Game] | Attempts left: {attempts_left} ")
		print("-" *40)

#It forces the user to select a number from the desired range and prevents crashes.
		try:
			x = int(input("| Enter a Number (1-10): "))
			if x <1 or x >10:
				print("Out of Range, Please Enter a Number Between")
				time.sleep(1.5)
				os.system('clear')
				continue
				
			user_guess.append(x)
				
		except ValueError:
			print("You can only enter numbers.")
			time.sleep(1.5)
			os.system('clear')
			continue
			
#It gives a warning based on the magnitude of the number and clears the screen.
		if x == target_number:
			print("You guessed the number.")
			print(user_guess)
			time.sleep(1.5)
			os.system('clear')
			break
			
		elif x < target_number:
			attempts_left -= 1
			if attempts_left > 0:
				print("➞ Increase the number")
				time.sleep(1)
				os.system('clear')
				
		else:
			attempts_left -= 1
			if attempts_left > 0:
				print("➞ Reduce the number")
				time.sleep(1)
				os.system('clear')

#Updates the Attempts Left value to 0 and tells the user.
	if target_number not in user_guess:
		time.sleep(1)
		os.system('clear')
		print(f"[Number Guessing Game] | Attempts left: {attempts_left} ")
		print("-" *40)
		print(f"Your limit has been reached. \nNumber kept: {target_number}")
		time.sleep(3.5)
		os.system('clear')
	
#It asks the user if they want to play again.
	while True:
		again = input("Would you like to play again? (y/n)= ").lower().strip()
		time.sleep(0.5)
		os.system('clear')
	
		if again == "n":
			print("Thank you for playing!")
			exit()
				
		elif again == "y":
			print("Loading...")
			time.sleep(1)
			os.system('clear')
			break
			
		else:
			print("[Out of Range], Please use 'y' for Yes and 'n' for No.")
			time.sleep(2.5)
			os.system('clear')
			continue
