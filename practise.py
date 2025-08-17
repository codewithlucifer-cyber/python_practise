# 1. Print your name and age on the screen.
a=str(input("enter name:-"))
b=str(input("enter age:-"))
print(a,b)


# 2. Take two numbers and print their sum.
a=int(input("enter number:-"))
b=int(input("enter number:-"))
print(a+b)

# 3. Take two numbers and print their subtraction.
a=int(input("enter number:-"))
b=int(input("enter second number:-"))
print(a-b)

# 4. Take two numbers and print their multiplication.
a=int(input("enter number:-"))
b=int(input("enter second number:-"))
print(a*b)

# 5. Take two numbers and print their division.
a=int(input("enter number:-"))
b=int(input("enter number:-"))
print(a/b)

# 6. Write a program to calculate the square of a number.
a=int(input("enter a number:-"))
print(a**2)

# 7. Write a program to calculate the area of a rectangle.
l=int(input("enter number:-"))
b=int(input("enter a number:-"))
print("area of reactangle is:-",(l*b))

# 9. Write a program to find the average of three numbers.
a=int(input("enter first number:-"))
b=int(input("enter  seecond number:-"))
c=int(input("enter third number:-"))
print((a+b+c)/3)

# 10. Write a program to check whether a number is positive, negative, or zero.
a=int(input("enter number:-"))
if a<0:
    print("negative number")
elif a>0:
    print("positive")
elif a==0:
    print("zero number")
else:
    print("invalid input")

# 11. Take a number and check if it is even or odd.
a=int(input("enter number:-"))
if a % 2==0:
    print("number is even")
else:
    print("number is odd")

# 12. Take a number and check if it is greater than 100 or not.
a=int(input("enter number:-"))
if a >100:
    print("number is bigger than 100")
else:
    print("number is smaller than 100")

# 13. Take two numbers and print the bigger one.
a=int(input("enter number:-"))
b=int(input("enter second number:-"))
if a>b:
    print("the bigger number is a..",(a))
elif a<b:
    print("bigger number is b...",(b))
else:
    print("number is invalid")

# 14. Write a program to check if a person is eligible to vote (age ≥ 18).
a=int(input("enter a number:-"))
if a>=18:
    print("elligible for the vote...")
else:
    print("not elligible for vote")

# 15. Write a program to check if a number is divisible by 5 or not.
a=int(input("enter number:-"))
if a % 5==0:
    print("number is divisable by 5...")
else:
    print("not divisable by 5")

# 16. Write a program to check if a number is divisible by both 3 and 7.
a=int(input("enter number:-"))
if a % 3==0 and a % 7==0:
    print("number is divisable by 3,7....")
else:
    print("not divisable by 3 and 7")

# 17. Write a program to find the greatest of three numbers.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("The greatest number is:", (a))
elif b >= a and b >= c:
    print("The greatest number is:", (b))
else:
    print("The greatest number is:", (c))

# 18. Write a program to check if a year is a leap year or not.
a=int(input("enter the year:-"))
if a % 400==0:
    print("leap year...")
elif a% 100==0:
    print("not leap year")
elif a% 4==0:
    print("leap year....")
else:
    print("not a leap year...")

# 19. Write a program to give grades based on marks: - Marks ≥ 90 → Grade A - Marks ≥ 75 →
# Grade B - Marks ≥ 50 → Grade C - Else → Fail
a=int(input("enter number:-"))
if a>=90:
    print("grade A")
elif a>=75:
    print("grade B")
elif a >=50:
    print("grade C")
else:
    print("fail")

# 20. Write a program that asks for a password, and prints 'Access Granted' if the password is
# correct, otherwise 'Access Denied'.
a=str(input("enter password:-"))
p=("lucifer is innocent")
if a==p:
    print("access granted...")
else:
    print("access denied....")