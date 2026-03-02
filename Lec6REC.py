# # Recursion : When a function calls itself repeatedly.

# def show(n):
#     print(n)

# show(5)


# # recursive function: 

# def show(n):
#     if n == 0:   # Base case: jaha par recursion ruke ushko base case kahte h.
#         return
#     print(n)
#     show(n-1)

# show(5)


# # facrorial of n:

# def fact(n):
#     if (n == 0 or n == 1):
#         return 1
#     return fact(n-1) * n
    
# res = fact(int(input("Enter a number: ")))
# print(res)

# # Write a recursive function to calculate the sum of first n natural numbers.

# def sum(n):
#     if n==0:
#       return 0
#     return sum(n-1) + n

# b = sum(int(input("Enter a number: ")))
# print(b)


