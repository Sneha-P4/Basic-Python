# Grade System
mark =  int(input("enter your mark:"))
if mark>=90:
    print("GRADE A")
elif mark>=80:
    print("GRADE B")
elif mark>=70:
    print("GRADE C")
else :
     print("FAIL")



# Biggest of Three Numbers
a = int(input("Enter first number :"))
b = int(input("Enter the second number :"))
c=int(input("Enter the Third number :"))
if a>=b and a>=c:
    print("Biggest number is:", a)
elif b>=a and b>=c:
    print("Biggest number is :", b)
else :
    print("Biggest number is :", c)


# Weekday Name
day = int(input("Enter the Number :"))
if day==1:
    print("Monday")
elif day ==2:
    print("Tuesday")
elif day ==3:
    print("Wednesday")
elif day ==4:
    print("Thursday")
elif day ==5:
    print("friday")
elif day ==6:
    print("Saturday")
elif day ==7:
    print("Sunday")
else :
    print("No WEEKDAY WAS THERE !")


# Electricity Bill

units = int (input("Enter units :"))
if units <= 100:
    bill = 0
elif units <=200:
    bill = (units -100)*5
else:
    bill = (100*5) + (units -200) *10
print("Electricity bill:",bill)

# Age Category

age = int(input("enter Your Age:"))
if age<=12:
    print("Child")
elif age <=19:
    print("Teenager")
elif age<=59:
    print("Adult")
else:
    print("Senior citizen")
