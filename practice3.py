name=input("enter your name")
email=input("enter your mail")
city=input("enter your city")
print("formatted name:", name.capitalize())
print("length:", len(name))
print("First character:", name[0])
print("last character:", name[-1])
if email.endswith ("@gmail.com"):
    print("gmail is valid")
else:
    print("gmail is invalid")

print("first a positiom:", name.find("a"))
print("total a count:", name.count("a"))
print("endswith:", name.endswith("hya") )
print("username format:",name.replace(" ", "_"))
