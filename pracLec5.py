# # Q1.Print numbers from 1 to 100.
# i = 1
# while i<=100:
#     print(i)
#     i += 1

# # Q2. Print numbers from 100 10 1.

# i = 100
# while i>0:
#     print(i)
#     i-=1

# # Q3. Print the multiplication table of a number n.
# n = int(input("Enter a number: "))
# i = 1
# while i<=10:
#     print(i*n)
#     i+=1

# # Q4. Print the elements of following list using loop:
# a = [1,4,9,16,25,36,49,64,81,100]

# i = 0
# while i < len(a):
#     print(a[i])
#     i+=1

# # Q5.
# heroes = ["ironman","thor","superman","batman"]

# i = 0
# while i < len(heroes):
#     print(heroes[i])
#     i+=1

# #Searching of any x in a tuple
# a = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

# x = 4
# i = 0
# while i < len(a):
#     if a[i]==x:
#         print("Data is: ",a[i])
#         break
#     else:
#         print("Data NOT found!!!")    
#     i += 1
# print("End") 


# # even numbers

# i = 1
# while i <= 100:
#     if(i % 2 == 0):
#         print(i)
#     i += 1    

# # odd numbers

# i = 1
# while i <= 100:
#     if(i % 2 == 1):
#         print(i)
#     i += 1


# # Print the elements of the following list using for loop:

# list = [1,4,9,16,25,36,49,64,81,100]

# for el in list:
#     print(el)


# # Search for a number x in this tuple using loop

# tup = (1,4,9,16,25,36,49,64,81,100)

# x = 25
# i = 0
# for el in tup:
#     if(el == x):
#         print(x)
#         i+=1
#         break
#     else:
#         print("Data NOT found!!!!")
# print("End")


# # Print the elements of the following list using a loop:
# # list = [1,4,9,16,25,36,49,64,81,100]

# for el in range(1,11):
#     print(el**2)


# # Search for a number x in this tuple using loop
# # tup = (1,4,9,16,25,36,49,64,81,100,49)

# x = 81
# for el in range(1,11):
#     if(el**2==x):
#         print(x)
#     else:
#         print("Data NOT found!!!!")
        


# '''
# Q5. Mixed (Input + List + Dict + Length + Loop)
# Write a program that:
# i. Takes 3 names as input from the user and stores them in a list.
# ii. create a dictionary with keys "count" (total number of names) and "names" (the list of names). Print the dictionary.
# iii. Finally, use a loop to print each name with the message: "Hello, <name>!".
# '''
# # i.
# a = input("Enter your name: ")
# b = input("Enter your name: ")
# c = input("Enter your name: ")

# list = []
# list.append(a)
# list.append(b)
# list.append(c)
# print("List",list)

# # ii.
# dict = {}

# dict["Count"] = len(list)

# names = {
#     "Name1":a,
#     "Name2":b,
#     "Name3":c
# }
# dict["names"] = names

# print("Dict: ", dict)

# # iii.
# i = 0
# while i<len(list):
#     print("Hello", list[i], "!")
#     i += 1

# '''
# Q6. (Input + String + List + Loop + Length)
# Write a program that:
# i. Takes a sentence from the user as input.
# ii. Splits it into words and stores them in a list.
# iii. Prints the total number of words.
# iv. Uses a loop to print each word with its index number.
# '''

# data = input("enter a sentence: ")

# print(data)

# b = data.split()
# print(b)

# print(len(b))
# # Hi, I'm a women with fine goals.

# i = 0
# while i<len(b):
#     print(i, b[i])
#     i += 1

# '''
# Q7. (Dict + Tuple + Operators + Loop)
# Write a program that:
# i. Creates a dictionary 'marks' where keys are subject names and values are tuples of marks like:
# marks = {"Math": (80, 90), "Science": (75, 88)}
# iii. For each subject, calculate the average marks using operators.
# iv. Print the subject name with its average.
# '''

# marks = {}

# m =89, 95, 78, 94, 63
# p = 98, 93, 85, 79, 95
# c = 65, 78, 79, 55, 90
# C = 99, 99, 98, 100, 99
# e = 98, 95, 97, 96, 99
 
# marks["Maths"] = m
# marks["Phy"] = p
# marks["Chem"] = c
# marks["CSE"] = C
# marks["eng"] = e

# print(marks)

# for subject in marks:
#     total = 0
#     count = 0
#     for mark in marks[subject]:
#         total += mark
#         count += 1 
#     avg = total/count
#     print(f"Average of {subject}:{avg}")


'''
Q8. (Set + List + Input + Loop)
Write a program that:
Takes 5 numbers as input from the user and stores them in a list.
Convert the list into a set to remove duplicates.
Print both the original list and the set.
Use a loop to print only the even numbers from the set.'''

# a = float(input("Enter a number: "))
# b = float(input("Enter a number: "))
# c = float(input("Enter a number: "))
# d = float(input("Enter a number: "))
# e = float(input("Enter a number: "))

# list = []
# list.append(a)
# list.append(b)
# list.append(c)
# list.append(d)
# list.append(e)
# print(list)
# a = set(list)
# print(a)

# for el in a:
#     if(el%2==0):
#         print(a)
#     el+=1    
#     # else:
#     #     print("ODD")    


# # printing multiplication table
# n = int(input())
# i = 1
# while i<=10:
#     print(i*n)
#     i+=1
# n = int(input())
# for i in range (1,11):
#     print(i*n)
#     i+=1

# # Print the elements of following list using loop:
# a = [1,4,9,16,25,36,49,64,81,100]

# i = 0
# while i<len(a):
#     print(a[i],i)
#     i+=1

# heroes = ["ironman","thor","superman","batman","Mummy","Papa"]
# a = heroes[0:len(heroes)]
# i = 0
# for i in heroes:
    



# i = 1
# while i<=100:
#     print(i)
#     i+=1


# i = 100
# while i>=1:
#     print(i)
#     i-=1


# a = [1,4,9,16,25,49,64,81,100]

# i = 0
# while i<len(a):
#     print(a[i])
#     i+=1
   

# a = float(input("Enter a number: "))

# i = 0
# while i<11:
#     print(i*a)
#     i+=1

# a = (1,4,9,16,25,49,64,81,100)
# x = 64

# i = 0
# for x in a:
#     if i<len(a):
#         print(a[i])
#     i+=1

# a = A
# print(a)

# x = int(input("x: "))
# y = int(input("y: "))

# for y in (1,21):
#     if y<=20:
#         print(x,"*",y,"=",x*y)
#     y+=1
# else:
#     print("rows limit is 20")

# x = int(input())
# y = int(input())

# i = 1
# while i<=y:
#     if y<=20:
#         print(i*x)
#     i+=1
# else:
#     print("out of range")


# print(int("101010",2))
# print(int("52",8))
# print(int("2a",16))

# print(bin(42))
# print(oct(42))
# print(hex(42))  

# print(ord("A"))
# print(ord("B"))
# print(ord("z"))
# print(ord("."))
# print(ord(" "))
# print(ord("a"))
# print(ord("b"))
# print(ord("Z"))
# print(ord("👀"))
# print(chr(65))



import keyword
print(keyword.kwlist)
print(int(12.87))