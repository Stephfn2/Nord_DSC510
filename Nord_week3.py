# DSC510-T303
# week 3 programming
# fiber optic cable price calculator with catch try blocks
# Author Stephanie Nord

# Change control log
#Change#:1
#Change: Added try except to catch non-numeric inputs
#        Added while loop to force the user to put in a
#         number instead of letter
#Lines Affected: 29-53
#Date of Change: 9-27-25
#Author: Stephanie Nord
#Change Approved by: Stephanie Nord

from datetime import datetime

# Intro page and company input
print("")
print('Welcome to Elite Fiber Optic Cable!')
print('''''''''''''''''''''''''''''''''''''''''')
input('Press Enter to continue')

print('Please enter your company name:')
name = input()

# Request amount of cable
print(f"Welcome, {name}. How many feet of fiber optic cable would you like?")

while True:
    try:
        # Get user input for the quantity of cable
        quantity = input("Please enter your amount of fiber optic cable in feet: ")

        # Debug: Use type to make sure input is a string
        print(f"{quantity=}, {type(quantity)=}")

        # Convert the input to float
        quantity = float(quantity)  # This will raise a ValueError if the input is not a valid number

        #make a discount calculator based on the amount purchased
        if quantity > 500:
            x = .55
        elif quantity > 250:
            x = .75
        elif quantity > 100:
            x = .85
        else:
            x = .95

        # If no error proceed to calculate the cost

        total_cost = x * quantity  # Total cost calculation

        # Print the receipt final total with company name, amount, date and time
        sentence = f"Thank you, {name}, for your purchase of {quantity} feet of fiber optic cable. Your total is ${total_cost:.2f}."
        print(sentence)

        # Exit loop after successful input and calculation
        break

    except ValueError:
        # Handle invalid input (non-numeric)
        print('Please enter a valid number for the fiber optic cable quantity.')

# Get the current date for the receipt
current_date = datetime.now().strftime("%m-%d-%y")
print("")

# Format and print the receipt
print(f"${total_cost:.2f}")

# Show cost for discount
print(f"Discounted rate applied: ${x:.2f} per foot")

print("")
print(f"Date: {current_date}")
print("")
print('Elite Fiber Optic Cable')
print('Call us at 1-800-555-3333')
print("")

# Wait for user input to exit
input('Press Enter to continue')