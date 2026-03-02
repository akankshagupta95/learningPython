# # Strings = String is data type that stores a sequence of characters. We can store string as any of the following ways:
# str1 = 'This is a string.'
# str2 = "Akanksha Gupta"
# str3 = """This is a string."""
# # We store str in different type of quotes so that python can easily resolve the gramatical conflicts. 

# # Escape sequence characters
str1 = "This is a string.\nWe are creating it in python" 
print(str1)
str2 = "This is a string.\tWe are creating it in python"
print(str2)

# # Concatenation = input ko typecaste nhi krenge to concatenation wala value print hoga.

# str1 = "Akanksha "
# str2 = "Gupta"
# str_f = str1 + str2
# print(str_f)

# a = input("enter a value :")
# b = input("enter a value :")
# c = a + b
# print(c)

# # Length of str
# str1 = "Akanksha"
# print(len(str1))
# str2 = "Gupta"
# print(len(str2))
# str_f = str1 + " " + str2
# print(len(str_f))

# # Indexing = Indexing means whenever we write a string every character gets a unique position and the numbering of position starts with 0, 1, 2, 3,....... and goes on.
 
# a = "Akanksha Gupta"
# ch = a[3]
# print(ch)
# print(a[4])

# # Slicing = Accesssing parts of a string.
# # str[starting_index : ending_index], # starting index will include in the part of slicing but not the ending index.

# str = "Akanksha Gupta"
# print(str[0:6])
# print(str[:6])
# print(str[3:8])
# print(str[0:8])
# print(str[9:14])
# print(str[9:])
# print(str[0:len(str)])
# print(str[:])

# # Negative index = last word ko -1 consider krte h aur fir -ve me increase krne lgte h -1,-2,-3,-4 and so on.....
# str = "Apple"
# print(str[-5:-2])

# # STRING FUNCTIONS

# # 1. str.endswith("er"), where er is last some letters of the given str. Returns True if str ends with er otherwise False.
# str = "I am studying Python from ApnaCollege."
# print(str.endswith("ge."))
# print(str.endswith("app"))

# # 2. str.capatalize() = capatalizes 1st character.
# str = "i am studying Python from ApnaCollege."
# print(str.capitalize())
# print(str)

# # 3. str.replace("old","new")
# str = "I am studying Python from ApnaCollege."
# print(str.replace("A","O"))
# print(str.replace("Python","JavaScript"))


# # 4. str.find("word/letter") = tells us the index of anything whatever we ask but if that is not in the given str it will give -1 as result.
# str = "I am studying Python from ApnaCollege."
# print(str.find("y"))
# print(str.find("Python"))
# print(str.find("Q"))

# # 5. str.count("word/letter") = count the occurance of word/letter.
# str = "I am studying Python from ApnaCollege from my home."
# print(str.count("a"))
# print(str.count("from"))

# print(str.rfind("a")) #returns last occurence of that character.


# # PRACTICE QUESTIONS

# # 1. WAP to input user's first name & print it's length.

# name = input("enter user's first name : ")
# print("Length of user's name : ",len(name))

# # 2. WAP to find the occurence of $ in a String.
# str = "I want to earn 50$MPA. But i think i will be able to make atleast 3$MPA till the end of my 3rd sem. But i will make about 45$MPA after my graduation."
# print(str.count("$"))

# #Conditional Statements [if-elif-else(Syntax)]

# """if(condition):
#        Statement1
#    elif(condition):
#        Statement2
#    else:
#        StatementN"""

# # e.g
# age = 75

# if(age==18):
#     print("Can apply for licence.")
# elif(age>=18 and age<=60):
#     print("Can drive.")    
# elif(age>=60):
#     print("Can not drive.")
# else:
#     print("Not eligible.")

# Light = "Green"

# if(Light == "Red"):
#     print("Wait")    # Indentation = Proper spacing 
# elif(Light == "Yellow"):
#     print("Ready")
# elif(Light == "Green"):
#     print("Go")
# else:
#     print("Light is broken")    

# print("end of code")


# number = 47.85

# if(number > 2):
#     print("greator than 2")
# elif(number > 3):
#     print("greater than 3")


# # Q. Grade students based on marks 
#     # Mark >= 90, grade = "A"
#     # 90 > Mark >= 80, grade = "B"
#     # 80 > Mark >= 70, grade = "C"
#     # 70 > MARK, GRADE = "D"

# marks = int(input("enter student marks :"))

# if(marks >= 90):
#     grade = "A"
# elif(marks < 90 and marks >80):
#     grade = "B"
# elif(marks < 80 and marks > 70):
#     grade = "C"
# else:
#     grade = "D"

# print("grade of student ->",grade)    


# # Nesting = if ke andar if statement ko apply karna, niche example se samjho🙃.......

# age = int(input("enter the age :"))

# if(age >= 18):
#     if(age>80):
#         print("Can't drive")
#     else:
#         print("Can drive")
# else:
#     print("Can't drive")












