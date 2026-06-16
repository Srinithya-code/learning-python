Name=input("enter your name")
age=int(input("enter your age"))
city=input("enter your city")
print("\nstudent details")
print("name:", Name)
print("age:", age)
print("city:",city)

#length of string
name=input("enter your name")
print("name:",name)
print("length:", len(name))

#print 1st and last charecter
str=input("enter the word")
print("1st charecter:",str[0])
print("2nd character:", str[-1])

#1st 3 chars and last 3 chars
str=input("enter a word")
print("first three letters:",str[0:3])
print("last three letters:",str[ -3:])

#capitalize
name=input("enter your name")
print("formatted name:", name.capitalize())


#replace word
str=("i love java")
print(str.replace("java","python"))

#count 
word=input ("enter a word")
print("number of a's:",word.count("a"))

#position
word=input("enter a word")
print("position of a:", word.find("a"))

#email validation 
email=input("enter your mail")
if email.endswith("@gmail.com"):
    print("Valid Gmail Address")
else:
    print("Invalid Gmail Address")

#username generator 
name1=input("enter first name")
name2=input("enter last name")
username=chr(name1[3:]+name2[:3]).lower()
print("username:", username )

