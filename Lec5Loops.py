# # Loops = Loops are used to repeat instructions.

# # while(keyword) Loops 

# # while True:
# #     print("hello") # Iterator = variable which defines the condition

# count = 1 
# while count <= 5:
#     print("Hello World!")
#     count += 1
# print(count)# last se koi mtlb nhi h, last val k baad yhi print hoga.

# # Iteration = The process of repetation of value is known as iteration.

# i = 1
# while i<=100000:
#     print("Akshu",i)
#     i+=1

# # nos print from 5 to 1
# i = 5
# while i>=0:
#     print("Akanksha", i)
#     i-=1

# # kabhi bhi apne programm me infinite loop nhi bnana chahiye kyoki wo programm run hota rhega aur website crash ho jayegi. 

# # Let's practice.

# #Print numbers from 1 to 100.
# i = 1
# while i<=100:
#     print(i)
#     i+=1
# print("Program Ended")

# #Print numbers from 100 10 1
# i = 100
# while i >= 1:
#     print(i)
#     i -=1
# print("Ended")

# # Print the multiplication table of a number n.
# i = 1 
# n = 19
# while i<=10:
#     print(i*n)
#     i+=1

# # Print the elements of following list using loop:
# a = [1,4,9,16,25,36,49,64,81,100]
# i = 0
# while  i < len(a):
#     print(a[i])
#     i+=1

# heroes = ["ironman","thor","superman","batman"]
# i=0
# while i<len(heroes):
#     print(heroes[i])
#     i+=1


# a = [1, 4, 66.7, 5, 4.9, 3]
# i=0
# while i<len(a):
#     print(a[i])
#     i+=1

# #  Traversing = apne loop me travel krna ek ek krke saare index pr pass jana.

# #Searching of any x in a tuple
# a = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
# x = 64
# i = 0
# while i<len(a):
#     if(a[i] == x):
#         print("Found at idx:",a[i])
#         break
#     else:
#         print("Data not found")      
#     i+=1
# print("End of loop")

# # Break: Used to terminate the loop when encountered.
# # Breaking of loop = ek baar data mil gya toh uske aage check nhi hoga aur hum loop se bahar aa jayenge.

# i = 1
# while i<=5:
#     print(i)
#     if(i==3):
#         break
#     i+=1
# print("End of loop")

# # Continue: Used to escape(skip) the required data.
# """Terminates execution in the current irritation  and continues excecution of the loop with the next irritation."""
# i = 0
# while i <= 5:
#     if(i == 3):
#         i += 1
#         continue
#     print(i)
#     i += 1

# # even numbers
# i = 1
# while i <= 10:
#     if(i % 2 == 0):
#         i += 1
#         continue
#     print(i)
#     i += 1

# # odd number
# i = 1
# while i <= 10:
#     if(i % 2 != 0):
#         i += 1
#         continue
#     print(i)
#     i += 1

# # for(keyword) loops: For loops are used for sequential traversal. For traversing list, str, tuples etc. 
# """For loop ek ek krke saare characters ko print karta hai."""

# nums = [1,2,3,4,5]

# for val in nums:
#     print(val)


# vaggies = ["Potato","Tomato","Ladyfinger","Banana","Brinjal"]

# for val in vaggies:
#     print(val)


# tup = (4,5,6,7,2,7,8,3,9)

# for val in tup:
#     print(val)


# str = "AkankshaGupta"
# for char in str:
#     print(char)
# else:
#     print("End")    

# str = "AkankshaGupta"
# for char in str:
#     if(char=='G'):
#         print("G is found")
#         break
#     print(char)

# print("End")


# # Print the elements of the following list using a loop:

# list = [1,4,9,16,25,36,49,64,81,100]

# for val in list:
#     print(val)


# # Search for a number x in this tuple using loop
# tup = (1,4,9,16,25,36,49,64,81,100,49) 

# x = 49
# idx = 0
# for val in tup:
#     if(val == x):
#         print("number found at idx=",idx)
#     idx+=1
   


# # Range():Range function returns a sequence of numbers, starting from 0 by default, and increment by one (by default), and stops before a specified number.
# '''
# start: with zero.
# stops:befor the number assigned.
# steps:increase by 1 in each step.
# range(): range ke parenthesis me jo bhi number likhte h wo stopping condition hota hai.
# '''

# for i in range(5):
#     print(i)

# for i in range(10):
#     print(i)


# for i in range(2,10): 
#     print(i)
# # ''' 
# # starting val(2) will be included and ending val(10) is excluded.
# # '''

# for i in range(2, 10, 2):
#     print(i)
# # '''
# # range(start, end, step)
# # start aur end toh pata hi hai, 
# # step:it means har baar no. kitne se badhega.
# # '''

# for i in range(1, 101, 2):
#     print(i)    #odd no.

# for i in range(2, 101, 2):
#     print(i)    #even no.


# # Print the elements of the following list using a loop:
# list = [1,4,9,16,25,36,49,64,81,100]
# a = range(1,11)
# for i in a:
#     print(i**2)


# # Search for a number x in this tuple using loop

# tup = (1,4,9,16,25,36,49,64,81,100,49)

# x = 49
# for i in tup:
#     if(i==x):
#         print(i)
#         break
#     print(i)

# '''
# linear search: ek ek krke saare elements ko search krna.
# '''

# # Let's practice (using for and range)

# # Print numbers from 1 to 100

# for i in range(1,101):
#     print(i)


# # Print numbers from 100 to 1

# for i in range(100, 0, -1):
#     print(i)


# # Print the multiplication table of n

# '''using while'''
# n = int(input("Enter a number:"))
# i = 1
# while i<=10:
#     print(i*n)
#     i+=1


# '''using for'''
# n = int(input("Enter a number:"))
# for i in range(1,11):
#     print(i*n)



# # Pass Statement: Pass is a null statement that does nothing. It is used as a placeholder for future code. 
# for i in range(5):
#     pass

# print("Some useful work.")


# if(i>5):
#     pass
# print("Some useful work.")


# # Let's practice

# # WAP to find the sum of first n numbers.
# '''by using while loop'''
# n = 5
# i = 1
# sum=0
# while i<=n:
#     sum+=i
#     i+=1

# print("sum:",sum)


# '''by using for loop'''
# n = 5
# sum = 0
# for i in range(1,n+1):
#     sum+=i

# print("Total sum = ", sum)



# # WAP to find the factorial of first n numbers.

# n = int(input("Enter a number:"))
# i = 1
# fact = 1
# for i in range(1,n+1):
#     fact *= i
#     i+=1
# print("Factorial :", fact)

