# print(bin(54)) # conversion of decimal to binary,  bin is for binary
# print(oct(54)) # conversion of decimal no. sys. to octal no. sys., oct is for octagonal
# print(hex(54)) # conversion of decimal no. sys. to hexadecimal no. sys., hex is for hexadecimal.

# print(bin(356))
# print(oct(356))
# print(hex(356))

# print(int("101100100",2)) # conversion of binary to decimal no. sys.
# print(int("544",8))   # conversion of octal to decimal no. sys.
# print(int("164",16))  # conversion of hexadecimal to decimal no. sys.

# # Ordinal & character: ord takes str as input and gives int as output while chr takes int as input and gives str a output.

# print(ord("g"))
# print(ord("G"))
# print(chr(65))
# print(chr(98))
# print(ord("."))
# print(ord(" "))

# a = 56
# b = 73
# # print("a+b") it will return "a+b" as output.
# print(eval("a+b"))

# HCF:

x = int(input("value1: "))
y = int(input("value2: "))

if x==0 or y==0:
    print("value must be non zero")
else:
    while y!=0:
        x,y=y,x%y
    print("gcd: ",x)



