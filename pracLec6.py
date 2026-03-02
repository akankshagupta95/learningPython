# # 🧩 Functions (Q1–Q5)

# # 1. Write a function greet(name) that prints "Hello, <name>!".
# # Example: greet("Akanksha") → Hello, Akanksha!

# def greet(name):
#     print("Hello,", name+"!")


# name = input("Enter your name: ")
# greet(name)


# # 2. Write a function add_numbers(a, b) that returns the sum of two numbers.

# def add_numbers(a,b):
#     sum = a+b
#     return sum

# x = int(input("Enter a number: "))
# y = int(input("Enter a number: "))

# print("sum: ", add_numbers(x,y))


# # 3. Write a function is_even(num) that returns True if a number is even, otherwise False.


# def is_even(num):
#     if num%2==0:
#         return True
#     else:
#         return False
    
# a = int(input("Enter a number: "))

# print(is_even(a))


# # 4. Write a function square_list(numbers) that takes a list of numbers and returns a new list with each number squared.
# # Example: [1, 2, 3] → [1, 4, 9]

# def square_list(numbers):
#     squared = [ ]
#     for num in numbers:
#         squared.append(num**2)
#     return squared

# numbers = list(map(int, input("Enter numbers seperated by space: ").split()))

# print(square_list(numbers))


# # 5. Write a function count_vowels(s) that returns how many vowels are in the given string.
# # Example: "hello" → 2

# a = input("Enter string: ")
# b = ["a","e","i","o","u","A","E","I","O","U"]

# def count_vowels(s):
#     count = 0
#     for i in list(filter(lambda x : x in b, s)):
#         count = count+1
#     return count

# print(count_vowels(a))


# # WAF to print the elements of a list in a single line.(list is the parameter)

# l1 = input("enter str seperated by comma: ").split()

# def elem_list(a):
#     for i in a:
#         print(i,end=" ")
#     print()

# print(l1)

# print(elem_list(l1))









# # WAF to print length of a list.(list is the parameter)


# def len_list(a):
#     print(len(a))


# l = ["akshu1","akshu","nandu","siddhi",10,20,30]
# print(len_list(l))








# #WAF to find the factorial of n.(n is the parameter)

# n = int(input("enter a number: "))

# def fact(a):
#     mul=1
#     for i in range(a,0,-1):
#         if i == 0 or i == 1:
#             return 1
#         return fact(a-1)*a

# print(fact(n))

# WAF to convert USD to INR .



# # Write a recursive function to calculate the sum of first n natural numbers



# def sum(n):
#     if n==0:
#         return 0
#     return sum(n-1)+n

# n = int(input("Enter a number: "))

# print(sum(n))






# # 🔁 Recursion (Q6–Q10)

# # 6. Write a recursive function print_numbers(n) that prints numbers from 1 to n.


# def print_number(n):
#     for i in range(1,n+1,1):
#         print(i)

# n = int(input("enter a number: "))
# print(print_number(n))

# # 7. Write a recursive function factorial(n) that returns the factorial of n.
# # Example: factorial(5) → 120



# def fact(n):
#     if n == 1 or n == 0:
#         return 1
#     return fact(n-1)*n

# n = int(input("Enter a number: "))

# print(fact(n))



# # 8. Write a recursive function sum_natural(n) that returns the sum of first n natural numbers.
# # Example: sum_natural(5) → 15


# def sum(n):
#     if n == 0:
#         return 0
#     return sum(n-1)+n

# n = int(input("enter a number:" ))
# print(sum(n))


# 9. Write a recursive function reverse_string(s) that returns the reverse of a string.
# Example: "abc" → "cba"


# def reverse_string(s):
#     return s[::-1]


# n = input("enter your name: ")

# print(reverse_string(n))


# def reverse_string(s):
#     if len(s)==0:
#         return s
#     return s[-1] + reverse_string(s[:-1])

# s = input("Enter your name: ")
# print(reverse_string(s))

# # 10. Write a recursive function fibonacci(n) that returns the nth Fibonacci number.
# # Example: fibonacci(6) → 8


# def fib(n):
#     if n<=1:
#         return n
#     return fib(n-1) + fib(n-2)


# n = int(input("Enter a number: "))
# print(fib(n))


# # Question 1
# # Write a recursive function find_hcf(a, b) that returns the HCF (GCD) of two numbers.
# # Then, write another function find_lcm(a, b) that uses the find_hcf function to compute the LCM of the same numbers.
# # Example:
# # Input → a = 12, b = 18
# # Output → HCF = 6, LCM = 36

# def gcd(a,b):
#     if b == 0:
#         return a
#     return gcd(b,a%b)

# def lcm(a,b):
#     return a*b/(gcd(b,a%b))

# a = int(input("Enter a number: "))
# b = int(input("Enter a number: "))
# print(gcd(a,b))
# print(lcm(a,b))
































# Question 2
# Write a recursive function hcf_list(numbers) that returns the HCF of all numbers in a list.
# Use it to find the LCM of the same list using the formula:
# Example:
# Input → [12, 18, 24]
# Output → HCF = 6, LCM = 72





















# Question 3
# Define a recursive function gcd_recursive(a, b) using Euclid’s algorithm.
# Then, create a wrapper function lcm_recursive(a, b) that calculates LCM using the GCD result.
# Test for:
# a = 15, b = 20
# a = 9, b = 6


# Question 4
# Write a recursive function find_hcf_three(a, b, c) that finds the HCF of three numbers using recursion.
# Then find the LCM of those three numbers using your function.
# Hint:
# Use find_hcf(a, find_hcf(b, c)) for recursion.
# Question 5
# Write a program using recursion and functions to take two numbers as input and:
# print their HCF using recursion,
# print their LCM using the HCF value,
# and finally, print the sum of HCF and LCM.
# Example:
# Input → a = 8, b = 12
# Output →
# HCF = 4
# LCM = 24
# Sum = 28











# a = input("Enter a string: ")

# b = a[-1]
# print(a[:-1]+b.upper())






# a = ["a","A","%","S"]
# b = []
# print(max(a))

def find_char(a, b):
    if b in a:
        c = a.index(b)
        return c + 1
    return "Not found"
    
a = input("Enter: ")
b = input("Enter: ")

print(find_char(a, b))