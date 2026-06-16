# concatination(1st type in strings)
str1="sri"
str2="nithya"
final_str=str1+str2
print(final_str)

str1="my name is srinithya.\nmy age is 21.\nseeking for it roles in web development.\nI created many web pages for my practice and experience.\ni learnt from basics and now i can manage doing a professional web pages.\n\t\tThank you"
print(str1)      #\n next line, \t tab space

#length of string(2nd type in strings) 
str="srinithya"
print(len(str))

str1="sri"
str2="nithya"
final_str="          "+str1+str2  #here it counts the empty space also
print(final_str)
print(len(final_str))

#indexing in strings
str="srinithya"
ch=str[4]
print(ch)

str="srinithya"
print(str[6]) 

#slicing in strings
str="srinithya"
print(str[:3])     # [:3]=[0:3], ending index is not included

str="python"
print(str[3:]) #[3:]=[3: lenght of string(last)]

str="learning python"
print(str[2:len(str)]) #2:len(str) means char2 to complete 

#negative index in slicing
str="srinithya"
print(str[-1 : -3]) #since -1 is to the right of -3, Python cannot move forward from a to h with a positive step, so it returns an empty string

str="nithya"
print(str[-5: -3])

#string functions
str="srinithya is a good girl."
print(str.endswith("irl.")) #("irl." is a sub set), returns true if string ends with subset

str="srinithya nyapathi"
print(str.capitalize()) #capitalizes the 1st character

str= "srinithya is a bad girl"
print(str.replace("bad","good")) # replaces the all occurances of old with new

str="i am learning python"
print(str.find("pyton"))  #returns 1st index of 1st occurance

str="srinithya is a good girl and she is also good a python"
print(str.count("good")) #counts the occurance of the subset in string