# Exercise 0: Example
def print_greeting():
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")

print_greeting()

# Exercise 1: Vowel or Consonant
def check_letter():
    letter = input("Enter a letter (a-z or A-Z): ").lower()

    if not letter.isalpha() or len(letter) != 1:
        print("Invalid input. Please enter a single alphabet letter.")
        return

    vowels = "aeiou"
    if letter in vowels:
        print(f"The letter {letter} is a vowel.")
    else:
        print(f"The letter {letter} is a consonant.")

check_letter()

# Exercise 2: Old enough to vote?
def check_voting_eligibility():
    try:
        age = int(input("Please enter your age: "))
        if age < 0:
            print("Invalid input. Age cannot be negative.")
        elif age >= 18:
            print("You are eligible to vote.")
        else:
            print("You are not eligible to vote yet.")
    except ValueError:
        print("Invalid input. Please enter a number.")

check_voting_eligibility()

# Exercise 3: Calculate Dog Years
def calculate_dog_years():
    try:
        dog_age = int(input("Input a dog's age: "))
        if dog_age < 0:
            print("Age cannot be negative.")
        elif dog_age <= 2:
            dog_years = dog_age * 10
        else:
            dog_years = 20 + (dog_age - 2) * 7
        print(f"The dog's age in dog years is {dog_years}.")
    except ValueError:
        print("Invalid input. Please enter a number.")

calculate_dog_years()

# Exercise 4: Weather Advice
def weather_advice():
    cold = input("Is it cold? (yes/no): ").strip().lower()
    raining = input("Is it raining? (yes/no): ").strip().lower()

    if cold == "yes" and raining == "yes":
        print("Wear a waterproof coat.")
    elif cold == "yes" and raining == "no":
        print("Wear a warm coat.")
    elif cold == "no" and raining == "yes":
        print("Carry an umbrella.")
    elif cold == "no" and raining == "no":
        print("Wear light clothing.")
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")

weather_advice()

# Exercise 5: What’s the Season?
def determine_season():
    month = input("Enter the month of the year (Jan - Dec): ").strip().capitalize()
    try:
        day = int(input("Enter the day of the month: "))

        if day < 1 or day > 31:
            print("Invalid day.")
            return

        if month == "Dec":
            season = "Winter" if day >= 21 else "Fall"
        elif month == "Jan" or month == "Feb":
            season = "Winter"
        elif month == "Mar":
            season = "Spring" if day >= 20 else "Winter"
        elif month == "Apr" or month == "May":
            season = "Spring"
        elif month == "Jun":
            season = "Summer" if day >= 21 else "Spring"
        elif month == "Jul" or month == "Aug":
            season = "Summer"
        elif month == "Sep":
            season = "Fall" if day >= 22 else "Summer"
        elif month == "Oct" or month == "Nov":
            season = "Fall"
        else:
            print("Invalid month entered.")
            return

        print(f"{month} {day} is in {season}.")

    except ValueError:
        print("Invalid input. Please enter a number for the day.")

determine_season()
