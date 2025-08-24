# Exercise 0: Example
#
# This is a practice exercise to help you understand how to write code "inside" a provided Python function.
#
# We'll create a function that checks a condition and prints a specific greeting message based on that condition.
#
# Requirements:
# - The function is named `print_greeting`.
# - Inside the function, declare a variable `python_is_fun` and set it to `True`.
# - Use a conditional statement to check if `python_is_fun` is `True`.
# - If `python_is_fun` is `True`, print the message "Python is fun!"

def print_greeting():
    # Your code goes here. Remember to indent!
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")

# Call the function
print_greeting()


# Exercise 1: Vowel or Consonant

def check_letter():
    letter=input('Enter "a" , "e" , "i" , "o" , "u" :')
    vowels=["a" , "e" , "i" , "o" , "u", "A" , "E" , "I" , "O" , "U"]
    if letter in vowels:
        print(f'The letter {letter} is a v')
    else:
        print(f'The letter {letter} is a consonant')

# Call the function
check_letter()


# Exercise 2: Old enough to vote?
#
# Write a Python function named `check_voting_eligibility` that determines if a user is old enough to vote.
# Fill in the logic to perform the eligibility check inside the function.
#
# Function Details:
# - Prompt the user to input their age: "Please enter your age: "
# - Validate the input to ensure the age is a possible value (no negative numbers).
# - Determine if the user is eligible to vote. Set a variable for the voting age.
# - Print a message indicating whether the user is eligible to vote based on the entered age.
#
# Hints:
# - Use the `input()` function to capture the user's age.
# - Use `int()` to convert the input to an integer. Ensure to handle any conversion errors gracefully.
# - Use a conditional statement to check if the age meets the minimum voting age requirement.

def check_voting_eligibility():
    # Your control flow logic goes here
    age=int(input('Please enter your age:'))
    voting_age=18
    if age <= 0:
        print('age cannot be negative ❌')
    elif age<voting_age:
        print('You can not vote❌')
    else:
        print('You can vote👍')
# Call the function
check_voting_eligibility()

# Exercise 3: Calculate Dog Years
#
# Write a Python function named `calculate_dog_years` that calculates a dog's age in dog years.
# Fill in the logic to perform the calculation inside the function.
#
# Function Details:
# - Prompt the user to enter a dog's age: "Input a dog's age: "
# - Calculate the dog's age in dog years:
#      - The first two years of the dog's life count as 10 dog years each.
#      - Each subsequent year counts as 7 dog years.
# - Print the calculated age: "The dog's age in dog years is xx."
# - Replace 'xx' with the calculated dog years.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Convert the string input to an integer using `int()`.
# - Apply conditional logic to perform the correct age calculation based on the dog's age.

def calculate_dog_years():
    # Your control flow logic goes here
    dog_age=int(input('Input a dog age:'))
    if dog_age== 1 or dog_age== 2 :
        print(f'The dogs age in dog years is {dog_age*10}')
    elif dog_age>2:
        print(f'The dogs age in dog years is {dog_age*7}')

# Call the function
calculate_dog_years()


# Exercise 4: Weather Advice
#
# Write a Python script named `weather_advice` that provides clothing advice based on weather conditions.
#
# Requirements:
# - The script should prompt the user to enter if it is cold (yes/no).
# - Then, ask if it is raining (yes/no).
# - Use logical operators to determine clothing advice:
#   - If it is cold AND raining, print "Wear a waterproof coat."
#   - If it is cold BUT NOT raining, print "Wear a warm coat."
#   - If it is NOT cold but raining, print "Carry an umbrella."
#   - If it is NOT cold AND NOT raining, print "Wear light clothing."
#
# Hints:
# - Use logical operators (`AND`, `OR`, `NOT`) in your if statements to handle multiple conditions.

def weather_advice():
    # Your control flow logic goes here
    is_cold=input('it is cold (yes/no)?').lower()
    is_raining=input('it is raining (yes/no)?')
    if is_cold=='yes' and is_raining:
        print("Wear a waterproof coat 🌧️")
    elif is_cold=='yes' and is_raining=='no':
        print("Wear a warm coat🧥")
    elif is_cold=='no' and is_raining=='yes':
        print("Carry an umbrella☔")
    elif is_cold=='no' and is_raining=='no':
        print("Wear light clothing😎")

# Call the function
weather_advice()


# Write a Python script named `fizz_buzz` that prints numbers from 1 to 50, but:
# - For multiples of 3, print "Fizz" instead of the number.
# - For multiples of 5, print "Buzz" instead of the number.
# - For multiples of BOTH 3 and 5, print "FizzBuzz".
#
# Requirements:
# - Use a loop to iterate through numbers from 1 to 50.
# - Use conditional statements to check divisibility.
# - Print each result on a new line.
#
# Hints:
# - Use the modulo operator `%` to check if a number is divisible by another.
# - Check for multiples of BOTH 3 and 5 first to avoid missing them.
#
def fizz_buzz():
    # Your loop and condition logic goes here
 for num in range(1,51):
    if num%3==0 and num%5==0:
        print('Fizzbuzz')
    elif num%3==0:
        print('Fizz')
    elif num%5==0:
        print('Buzz')
    else:
        print(num)
# Call the function
fizz_buzz()