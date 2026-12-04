#user enters minutes numerically
minutes=int(input("Enter the number of minutes to change into years and days: "))

print(" ")
#since 1day == 1440 minutes
approximately_days= int((minutes/1440)) 

#assume leap year have 366 days we consider also number of days in each year
year=int(input("Enter current year: "))

if (year%400 == 0) or (year%4 ==0 and year%100 != 0) :
    approximately_number_of_years= int((minutes/525600))
else:
    approximately_number_of_years= int((minutes/527040))

print(" ")
print(f"{minutes} minutes is approximately {approximately_number_of_years} years and {approximately_days} days")