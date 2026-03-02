# # Print numbers from 0 to 3.

# i = 1
# while i<=5:
#     print(i)
#     i+=1

# i = 5
# while i>0:
#     print(i)
#     i-=1

# for i in range(1,21,1):
#     print(i)

# name = "Akanksha Gupta"
# for i in name:
#     print(i+ ", ")

# colors = ["Red", "Green", "Blue", "Yellow"]
# for color in colors:
#     print(color)
#     for i in color:
#         print(i)

# star = ["*","* *","* * *","* * * *","* * * * *"]
# for i in star:
#     print(i)

# for k in range(1,6):
#     print(k)




# i = 0
# while i<=3:
#     print(i)
#     i+=1

# for i in range(4):
#     print(i)

# i=0
# while i<=40:
#     i = int(input("Enter a number: "))
#     print(i)
# else:
#     print("Done with the loop.")



# def find_char(a, b):
#     if b in a:
#         c = a.index(b)
#         print(c)
#     else:
#         print("not found")

# a = input("Enter the str value: ")
# b = input("Enter a character: ")
# find_char(a,b)



# i = 0
# while i<=10000:
#     print("Jai Chhath Mata.")
#     i+=1

# for i in range(1,10000,1):
#     print("Jai Chhath Mata.")


# # 🧠 For Loop Questions
# # Write a program to print numbers from 1 to 10 using a for loop.

# for i in range(1,11,1):
#     print(i)

# # Write a program to print all even numbers between 1 and 50 using a for loop.

# for i in range(1,51,1):
#     if i%2==0:
#         print(i)

# # Write a program to find the sum of first 10 natural numbers using a for loop.

# sum = 0
# for i in range(1,11,1):
#     sum+=i
# print(sum)

# # Write a program to print the multiplication table of any number entered by the user.

# mul = float(input("Enter a number: "))
# for i in range(1,11,1):
#     table = mul*i
#     print(table)

# #Write a program to print each character of a string using a for loop.

# a = input("Enter a word: ")
# for b in a:
#     c = a.index(b)
#     print(b)

# # Write a program to count the number of vowels in a given string using a for loop.

# a = input("Enter a str value: ")
# b = "aeiouAEIOU"
# count = 0
# for ch in a:
#     if ch in b:
#         count+=1
# print(count)

# # Write a program to find the factorial of a number using a for loop.

# a = int(input("Enter a number: "))
# fact = 1
# for i in range(1,a+1,1):
#     fact = fact*i
# print(fact)     

# # Write a program to print all elements of a list using a for loop.

# a = ["green", "red", "purple", "orange", "black", "pink"]

# b = a.index
# for b in a:
#     print(b)

# # Write a program to find the largest number in a list using a for loop.

# #note: numbers = list(map(int, input("Enter numbers seperated by space: ").split()))


# a = [12, 34, 100, 56, 78, 90]

# a.sort()
# for i in a:
#     b = a[-1]
# print(b) 

# # Write a program to print numbers from 10 to 1 in reverse order using a for loop.

# for i in range(10,0,-1):
#     print(i)




# # 🔁 While Loop Questions:

# # Write a program to print numbers from 1 to 10 using a while loop.

# i = 1
# while i<=10:
#     print(i)
#     i+=1

# Write a program to calculate the sum of digits of a given number using a while loop.

























# Write a program to reverse a number using a while loop.







# Write a program to count how many digits are in a given number using a while loop.

# a = input("Enter the number: ")
# # print(a)

# count = 0
# while <len(a):

    

















# Write a program to print the Fibonacci sequence up to n terms using a while loop.
# Write a program that keeps asking the user to enter a number until they enter 0, then print the sum of all entered numbers.
# Write a program to find the product of all digits of a given number using a while loop.
# Write a program to check whether a number is a palindrome or not using a while loop.
# Write a program to print all numbers between 1 and 100 that are divisible by both 3 and 5 using a while loop.
# Write a program that asks the user to guess a number between 1 and 10 until they guess it correctly (use a while loop).






def geometric_sum(n):
    if n == 0:
        return 0
    return geometric_sum(n-2) + 1/(n-1)**2

n = int(input())


print(f"{geometric_sum(n):.6f}")



