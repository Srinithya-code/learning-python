numbers=[12,45,7,89,23]
largest=numbers[0]     #largest number
for number in numbers:
    if number>largest:
       largest=number
print(largest)


numbers=[12,45,7,89,73]
smallest=numbers[0]
for num in numbers:   #smallest number
    if num<smallest:
        smallest=num
print(smallest)


numbers=[12, 45, 7, 89, 23]
largest=numbers[0]
second_largest=numbers[0]
third_largest=numbers[0]
for num in numbers:    #3rd largest
    if num>largest:
            third_largest=second_largest
            second_largest=largest
            largest=num
    elif num>second_largest:
         third_largest=second_largest
         second_largest=num
    elif num>third_largest:
         third_largest=num
print(third_largest)


numbers=[50, 10, 80, 30, 90, 20]
largest=numbers[0]
second_largest=numbers[0]
third_largest=numbers[0]
fourth_largest=numbers[0]
for num in numbers:
    if num>largest:
          fourth_largest=third_largest
          third_largest=second_largest
          second_largest=largest
          largest=num
    elif num>second_largest:
         third_largest=second_largest
         second_largest=num
    elif num>third_largest:
         fourth_largest=third_largest
         third_largest=num
    elif num>fourth_largest:
         fourth_largest=num
print(fourth_largest)


numbers=[1,2,3,4,5,6]
count=0
for num in numbers :  #count of even numbers 
     if num%2==0:
          count+=1
print(count)


numbers=[1,1,2,2,3,3,5,5]
duplicate=[]
for num in numbers:   #duplicate removes
     if num not in duplicate:
          duplicate.append(num)
print(duplicate)


numbers=[1,2,3,4,5]
result =[numbers[-1]] +numbers[:-1] #changing position
print(result)


numbers=[1,2,3,5,6]
for i in range(1,7): # missing number 
    if i not in numbers:
        print(i)


numbers=[4,5,1,2,1,2,5]
for num in numbers:    #finding non repeating elements
    if numbers.count(num) ==1:
         print(num)
    
data=[
      [1,3,5],
      [2,4,6]
 ]
data[0]=[1,3,5]
data[1]=[2,4,6]
result=(data[0]+data[1])
result.sort()
print(result)




    

