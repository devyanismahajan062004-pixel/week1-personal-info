# Name: Devyani
# Project: Personal Information Manager
# Description: This program stores and displays personal information.
# Storing personal details (static information)

name = "Devyani"     # String: stores name
age = 21            # Integer: stores age
city = "Jalgaon"     # String: stores city
hobby = "Dancing"    # String: stores hobby
# Getting user input

favorite_food = input("Enter your favorite food: ").strip()
if favorite_food == "":
    favorite_food = "Not provided"

favorite_color = input("Enter your favorite color: ").strip()
if favorite_color == "":
    favorite_color = "Not provided"
# Calculating age in months
age_in_months = age * 12
# Displaying all information

print("\n" + "=" * 40)
print("✨ Welcome to Personal Information Manager ✨")
print("=" * 40)

print(f"Name           : {name.upper()}")
print(f"Age            : {age} years ({age_in_months} months)")
print(f"City           : {city.title()}")
print(f"Hobby          : {hobby.capitalize()}")

print("-" * 40)

print(f"Favorite Food  : {favorite_food.capitalize()}")
print(f"Favorite Color : {favorite_color.capitalize()}")

print("=" * 40)
print("🙏 Thank you for using the program. Goodbye!")
print("=" * 40)
