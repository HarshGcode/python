# Body Mass Index Calculator
print("BMI CALCULATOR")

# Taking weight in kilograms from the user
weight = float(input("Enter your weight in kilograms: "))

# Taking height input in feet and inches
feet = int(input("Enter your height - Feet: "))  # User inputs height in feet
inches = int(input("Enter your height - Inches: "))  # User inputs height in inches

# Converting height to meters
height_in_meters = (feet * 0.3048) + (inches * 0.0254)

# Calculating BMI using the formula
bmi = weight / (height_in_meters ** 2)

# Displaying the BMI result
print(f"Your BMI is: {bmi:.2f}")  # Limiting BMI to 2 decimal places

# Adding a BMI category to interpret the result
if bmi < 18.5:
    print("You are underweight.")
elif 18.5 <= bmi < 24.9:
    print("You have a normal weight.")
elif 25 <= bmi < 29.9:
    print("You are overweight.")
else:
    print("You are obese.")
