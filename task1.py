# 1. Find the Smallest Number---
a = 100
b = 80
if a<b:
    print("a is smaller:",a)
else:
    print("b is smaller:",b)

# 2. Check Even or Odd---
num=22
if num%2==0:
    print("it is even",num)
else:
    print("it is odd",num)

# 3.  Write a program to check whether the number is positive, negative, or zero
a=000
if a>0:
    print("it is positive number:",a)
elif a<0:
    print("it is negative number:",a)
else:
    print("the given number is zero:",a)

# 4. Find the Biggest Among Three Numbers----
a = 100
b = 400
c = 300
if (a==b and a>c):
    print("a and b are equal and biggest numbers:",a,b)  
        
elif (a==c and a>b):
     print("a and c are equal and biggest numbers:",a,c)

elif (b==c and b>a):
    print("b and c are equal and biggest numbers:",b,c)

elif (a>b and a>c):
    print("a is biggest number Among Three Numbers:",a)
elif (b>a and b>c ):
    print("b is biggest number Among Three Numbers:",b)
elif (c>a and c>b):
    print("c is biggest number Among Three Numbers:",c)

else:
    print("all numbers are same:",a,b,c)

# 5. Check Voting Eligibility---
age=15
if(age>=18):
    print("you are eligible for vote:",age)
else:
    print("you are not eligible for vote:",age)

# 6. Write a program to check whether the number is divisible by 5.-----
num=21
if num%5==0:
    print("number is divisible by 5")
else:
    print("number is not divisible by 5")


# 7.Check whether the number is divisible by both 3 and 5.----
num = 15
if(num%3==0 and num%5==0):
    print("the number is divisible by both 3 and 5")
else:
    print("the number is not divisible by both 3 and 5")


# 8. Write a program to check whether a student passed or failed ,Passing marks are 40.----
stu=40
if stu>=40:
    print("you are pass the exam",stu)
else:
    print("you are fail in the exam",stu)


# 9.  Write a program to calculate the grade.------
# 90-100 = A Grade
# 80-89  = B Grade
# 70-79  = C Grade
# 40-69  = D Grade
# Below 40 = Fail

marks=890
if (marks>=90):
    print("A Grade")
elif (marks>=80 ):
    print("B Grade")
elif (marks>=70 ):
    print("c Grade")
elif (marks>=40 ):
    print("D Grade")
else:
    print("Fail")


# 10. Write a program to check whether the given year is a leap year.----
year=1900
if(year%400==0):
     print("it is a leap year")
elif(year%100==0):
   print("it is not a leap year")
elif(year%4==0):
   print("it is  a leap year")
else:
    print("it is not a leap year")



# 11. Write a program to check whether both strings are equal or not.-------
a = "python"
b = "python"
if (a==b):
    print("both strings are equal: ",a,b)
else:
    print("both are not equal: ",a,b)


# 12.  Write a program to identify the age category.------------
# Below 13 = Child
# 13-19 = Teenager
# 20-59 = Adult
# 60 and above = Senior Citizen
age=16
if(age>=60):
    print(" you are  Senior Citizen")
elif(age>=20):
    print(" you are  Adult")
elif(age>=13):
    print(" you are  Teenager")
elif(age<13 and age>0):
    print(" you are  Child")
else:
    print("enter correct age")


# 13. Check whether the username and password are correct.
# Username should be "admin".
# Password should be "12345".
username = "admin"
password = "12345"
name="akash"
if(username=="admin" and password=="12345"):
    print("Welcome:",name)
else:
    print("invalid username and password")


#  14. Simple Calculator  , Perform addition, subtraction, multiplication, or division----------
# based on the given operator.
a = 27
b = 10
operator = "!"
if(operator=="+"):
    print(a+b)
elif(operator=="-"):
    print(a-b)
elif(operator=="*"):
    print(a*b)
elif(operator=="/"):
    print(a/b)
elif(operator=="%"):
    print(a%b)
else:
    print("select correct operator")






