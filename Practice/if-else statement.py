#check even or odd
num=int(input("Enter a number:"))
if num%2==0:
    print("Event number")
else:
    print("Odd number")

#check pass or fail
marks=float(input("Enter your marks:"))
if marks>=35:
    print("you are pass")
else:
    print("you are fail")

#find greater of 2 numbers
num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
if num1>num2:
    print(num1, "is greater")
else:
    print(num2, "is greater")

#find smaller of 2 numbers
num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
if num1>num2:
    print(num2, "is smaller")
else:
    print(num1, "is smaller")

#check vowel or consonant
char=input("enter a character:")
if char in ("aeiouAEIOU"):
    print("vowel")
else:
    print("consonant")

#check uppercase or lowercase
char=input("enter a character:")
if char.isupper():
    print("uppercase")
else:
    print("lowercase")

#check divisible by 3 and 5
num=int(input("Enter a number:"))
if num%3==0 and num%5==0:
    print("Divisible by both 3 and 5")
else:
    print("Not divisible by both 3 and 5")  

#check sufficient balance
balance=float(input("Enter your balance:"))
withdrawal=float(input("Enter withdrawal amount:"))
if balance>=withdrawal:
    balance=balance-withdrawal
    print("Withdrawal successful. Remaining balance:", balance)
else:
    print("Insufficient balance. Withdrawal failed.")

#check leap year
year=int(input("Enter a year:"))
if (year%4==0 and year%100!=0) or (year%400==0):    
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")