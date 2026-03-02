# # Function: Block of statements that peform a specific task. Jab ek hi kaam ko krne k liye baar baar same code ko likhna pdta h, toh wo ek glt tarikaa h code krne ka, kyoki function ushi kaam ko ekhi baar me kr dega.

# # for example:

# a = 5
# b = 10

# sum = a+b
# print(sum)

# # more lines of code: Redundant of code
# a = 3
# b = 14

# sum = a+b
# print(sum)
# # more lines of code
# a = 53
# b = 107

# sum = a+b
# print(sum)

# # ab dekho 'function' ishi kaamko kaise ek baar me krega!

# #  function input leta h aur output return krta h.

# def calc_sum(a, b):        #defining fun, (a, b)=parameters
#     sum = a + b
#     print(sum)
#     return sum

# x = int(input("enter a number: "))
# y = int(input("enter a number: "))
# calc_sum(x,y) #Calling of function


# def calc_sum(a, b):
#     return(a+b)

# sum = calc_sum(23, 56)
# print(sum)


# def print_hello():
#     print("hello")

# output = print_hello()
# print(output) # jo fun output me koi value return nhi krta, uska output None aa jata h.


# # average of 3 nos. : 

# def calc_avg(a,b,c):
#     res = (a+b+c)/3
#     print(res)
#     return res

# x = int(input("Enter a number: "))
# y = int(input("Enter a number: "))
# z = int(input("Enter a number: "))

# calc_avg(x,y,z)


# # Types of functions:
# # 1.   Built- in functions:

# print("apnacollege","akankshagupta") # sep = " " and end = "\n" automatically defined.

# print("apnacollege", end = " ")
# print("apnacollege","akshu",sep=",")


# print("apnacollege", end = "$")
# print("apnacollege")

# # len() 
# # range()
# # type()


# # 2. User defined function:

# # Default parameters :

# def calc_prod(a=1, b=1):
#     print(a*b)
#     return a*b

# calc_prod()

# def calc_prod(a, b=1):
#     print(a*b)
#     return a*b

# calc_prod(3)

# # # NOTE: non- default argument pahle aane chahiye default argument se

# # WAF to print length of a list.(list is the parameter)
# def len_list(a):
#     print(len(a))
#     return a

# x = list(map(int,input("Enter: ").split()))
# len_list(x)


# # WAF to print the elements of a list in a single line.(list is the parameter)

# l1 = ["thor", "ironman", 23, 45, "akanksha", 20, "nandini"]

# def print_list(list):
#     for item in list:
#         print(item, end = " ")
#     print()

# print_list(l1)

# #WAF to find the factorial of n.(n is the parameter)
# def fact(n):
#     a = 1
#     for i in range(n,0,-1):
#         a = a*i
#     return a

# x = int(input("Enter a no.: "))
# mul = fact(x)
# print("fact: ", mul)


# # WAF to convert USD to INR .

# def ind_rup(x):
#     inr = x*83
#     print(inr, "INR")
#     return inr

# a = int(input("Enter USD: "))
# ind_rup(a)



# def print_num(a):
#     if a%2==0:
#         print("EVEN")
#     else:
#         print("ODD")
#     return a

# num = int(input("Enter a number: "))
# print_num(num)