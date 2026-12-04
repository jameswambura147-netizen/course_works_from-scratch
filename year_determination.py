#allows user to enter year and display year type leap or normal

year=int(input("Enter year to determine its type: "))

print(" ")
if (year%4==0 and year%100 !=0) or (year%400 ==0):
    print(f"{year}  is a Leap year with 366 days.")
else:
    print(f"{year}  is a Normal year 365 days.")