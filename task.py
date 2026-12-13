print("Welcome to Python Pizza Deliveries!")
bill = 0
size = input("Which size you want pizza? S ,M or L: ")
if size == "S":
    bill += 15
elif size == "M":
    bill += 20
else :
    bill += 25
pep = input("Do you want pepperoni on your pizza? Y or N: ")
if pep == "Y":
    bill += 2
cheese = input("Do you want extra cheese? Y or N: ")
if cheese == "Y":
    bill += 3

print(f"Your total bill is ${bill} sir thank you")
