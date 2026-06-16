age=int(input("enter your age"))#if statement is printed
if(age>=18):
    print("can vote")
else:
    print("not eligible")

light="red"         
if (light == "green"):
    print("go")
elif(light == "red"):     #elif statement is printed
    print("stop")
elif(light == "yellow"):
    print("look")
print("end of code" )

light="pink"
if (light == "green"):
    print("go")
elif(light == "red"):
    print("stop")
elif(light == "yellow"):
    print("look")
else:                           #else statement is printed
    print("light is broken")

grade=int(input("enter your grade"))
if(grade>=90 ):
    print("grade= A")
elif(grade >= 80):
    print("grade=B")
elif(grade >=70):
    print("grade=c")
else:
    print("grade D")

                             #NESTING statement is printed
age=95
if(age>=18):
    if(age>=80):
        print("cannot drive")
    else:
        print("can drive")
else:
    print("cannot drive")



 