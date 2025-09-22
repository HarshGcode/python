from datetime import date

def calculate_age(birthdate):
    # Get today's date
    today = date.today()
    
    # Calculate the age
    age = today.year - birthdate.year
    
    # Check if the birthday has occurred this year yet
    if (today.month, today.day) < (birthdate.month, birthdate.day):
        age -= 1
    
    return age

# Input from the user: year, month, day of birth
year = int(input("Enter your birth year (YYYY): "))
month = int(input("Enter your birth month (MM): "))
day = int(input("Enter your birth day (DD): "))

# Create a date object for the birthdate
birthdate = date(year, month, day)

# Calculate and display the age
age = calculate_age(birthdate)
print(f"Your current age is: {age} years old.")
