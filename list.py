marks=[97.5,96.8,99,100]
print(marks)
print(type(marks))
print(len(marks))
print(marks[3])


#can store elements of different types
student=("nithya",99.5, 100)
print(student)

#mutable(changable)
student=["nithya",99.5,100]
print(student[0])
student[0]="srinithya"
print(student)


#slicing in list
num=[1,2,3,4]
print((num[1:3]))
print((num[:3]))
print((num[1:]))
print((num[-3:-1]))


#list methods 

# 1. finding largest number without max()
number = [10, 5, 20, 8]

largest = number[0]

for num in number:
    if num > largest:
        largest = num

print(largest)


#2. finding smallest number without min()
number=[1,100,-3,9]
smallest = number[0]
for num in number:
    if num<smallest:
        smallest=num
print(smallest)


#3.Reverse a List Using Slicing
number=[1,2,3,4,5,6,7,8,9]
print (number[::-1])


#3. Remove Duplicates
numbers = [1, 2, 2, 3, 4, 4, 5]

unique = []

for item in numbers:
    if item not in unique:
        unique.append(item)

print(unique)
#4. remove duplicate names

names="sri","nithya","sri"
unique=[]
for item in names:
    if item not in unique:
        unique.append(item)
print(unique)


#finding second largest number
number=[21,24,26,23]
largest = number[1]
second_largest=number[1]
for  num in number :
    if num>largest:
        second_largest=largest
    elif num > second_largest and num != largest:
        second_largest = num

        largest=num
print(second_largest)


#finding largest and smallest numbers in a single loop
number=[21,23,45,48]
largest = number[0]
smallest=number[0]
for num in number:
    if num>largest:
        largest=num
    if num<smallest:
        smallest=num
print(largest, smallest)

#Find the Third Largest Number
number=[23,24,25,26]
largest=number[0]
second_largest=number[0]
third_largest=number[0]
for num in number:
    if num in number:
            third_largest=second_largest
            second_largest=largest
            largest=num
    elif num> third_largest and num!=second_largest:
         third_largest=second_largest
         second_largest=num
    elif num > third_largest and num != second_largest and num != largest:
        third_largest = num
    print(third_largest)

