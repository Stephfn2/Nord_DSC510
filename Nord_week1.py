# DSC510-T303
# week 2 programming
# fiber optic cable price calculator
# Author Stephanie Nord


# intro page company input
print("")
print('Welcome to Elite Fiber Optic Cable!')
print('''''''''''''''''''''''''''''''''''''''''')
input('press enter to continue')
print('Please enter your company name:')
name = input()

# request amount of cable

print(f"Welcome, {name} how many feet of fiber optic cable would you like?")
quantity = int(input())

# calculation for set price and requested amount
x = .95
total_cost: float = x * quantity
from datetime import datetime

# retrieve date
current_date = datetime.now().strftime("%m-%d-%y")
print("")

# format receipt to look like a company's receipt with
# include company name, number of feet to be installed, and total cost

sentence = f"Thank you {name} purchase of {quantity} feet of fiber optic cable installation your total is "
print(sentence)
print('${:.2f}'.format(total_cost))
print("")
print(current_date)
print("")
print('Elite Fiber Optic Cable')
print('Call us at 1 800 555 3333')
print("")
print("")
input('press enter to continue')

