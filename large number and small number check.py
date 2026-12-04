#user enters three numbers and we compare using if statements to obtain largest and smallest

number_1 = float(input("Enter the first number: "))
number_2 = float(input("Enter the second number: "))
number_3 = float(input("Enter the third number: "))

#to find largest
if (number_1 > number_2) and (number_1 > number_3):
    largest = number_1
elif (number_2 > number_1) and (number_2 > number_3):
    largest = number_2
else:
    largest = number_3

#to find smallest
if (number_1 < number_2) and (number_1 < number_3):
    smallest = number_1
elif (number_2 < number_1) and (number_2 < number_3):
    smallest = number_2
else:
    smallest = number_3

print(f"The largest number is: {largest:.0f}")
print(f"The smallest number is: {smallest:.0f}")

if largest == smallest :
    print("All three numbers are equal")