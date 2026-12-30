#positive , negative and zero numbers
num=int(input("Enter a number:"))
if num>0:
    print("Positive number")    
elif num==0:
    print("Zero")
else:
    print("Negative number")

#compare two numbers
num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
if num1>num2:
    print(num1, "is greater")
elif num1<num2:
    print(num2, "is greater")
else:
    print("Both numbers are equal")

#classify age group
age=int(input("Enter your age:"))
if age<13:
    print("Child")
elif age>=13 and age<20:
    print("Teenager")
elif age>=20 and age<60:
    print("Adult")
else:
    print("Senior Citizen")

#calculate grade based on marks
marks=float(input("Enter your marks:"))
if marks>=90:
    print("Grade A")
elif marks>=80:
    print("Grade B")
elif marks>=70:
    print("Grade C")
elif marks>=60:
    print("Grade D")
elif marks>=50:
    print("Grade E")
else:
    print("Grade F")

#traffic light instructions
light_color=input("Enter the traffic light color (red, yellow, green): ")
if light_color.lower()=="red":
    print("Stop")   
elif light_color.lower()=="yellow":
    print("Get ready to move")
elif light_color.lower()=="green":
    print("Go")
else:
    print("Invalid color")
