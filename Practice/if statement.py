#Q1 check positive number
num = int(input("Enter a number: "))
if num > 0:
    print("POSITIVE")

#Q2 check voting elibility
age = int(input("Enter your age: "))
if age >= 18:
    print("eligible to vote")

#Q3 convert divisible by 5
num = int(input("Enter a number: "))
if num % 5 ==0:
    print("Divisible by 5")

#Q4 convert negative to positive
num = int(input("Enter a number: "))
if num < 0:
    print("positive no. is :", -num)

#Q5 apply shopping discount
amt= float(input("Enter the amount: "))
if amt>1000:
    discount = amt * 0.1
    final_amt = amt - discount
    print("Discounted amount is:", final_amt)

#Q6 update maximum value
num1= int(input("Enter first number: "))
num2= int(input("Enter second number: "))
if num2>num1:
    num1=num2
    print("Maximum value is:", num1)

#Q7 add passing marks
marks = int(input("Enter your marks: "))
if marks<35:
    marks=marks+5
    print("Updated marks are:", marks)

#Q8 apply delivery charge
amt = float(input("Enter the amount: "))
if amt<500:
    delivery_charge = 50
    final_amt = amt + delivery_charge
    print("Final amount with delivery charge is:", final_amt)

#Q9 limit maximum speed
speed = int(input("Enter your speed: "))
if speed >80:
    speed=80
    print("Speed limited to:", speed)

#Q10 check even
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even number")
