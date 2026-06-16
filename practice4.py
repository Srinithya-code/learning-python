number = int(input("enter a number"))   #odd number printed
if number % 2 != 0 :
    print(" odd number ")
else:
    print("even number")



age=int(input("enter your age"))      #eligibility for voting printed
if age >= 18:
    print("eligible for voting")
else:
    print("not eligible for voting")



num1=int(input("enter first number"))
num2=int(input("enter second number"))
num3=int(input("enter third number"))    #greatest number printed
if num1>num2 and num1>num3:
    print(" num1 is greatest")
elif num2>num1 and num2>num3:
    print("num2 is greatest")
else:
    print("num3 is greatest")



grade =int(input("enter your grade"))
if grade >= 90:              #printed grades
    print("grade A")
elif grade >=80:
    print("grade B")
elif grade >= 79:
    print("grade c")
elif grade >= 69:
    print("grade D")
else:
    print("fail")


    #even or odd

num=int(input("enter a number"))
if num > 0:
    print("even number")
else:
    print("odd number")

#positive or negative
if num > 0:
    print("positive number")
else:
    print("negative number")


#multiple of 5
if num%5==0:
    print("multiple of 5")
else:
    print("not a multiple of 5")


#valid username and password
username=input("enter username")
password=int(input("enter password"))
if username == "admin":
   print( "valid")
else:
    print("invalid username")
if password == "1234":
    print("valid")
else:
    print("password is not valid")


#leap year
year = int(input("Enter year: "))

if year % 4 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")



        
           
