# list = ["Akanksha", "Sidhi",5, {1,3,4},5, 4+3j, 12, 5, 30.87]
# print(list)

# list.append("Nandini")
# print(list)

# list.insert(4,6754)
# print(list)

# list.remove(5) # remove int
# print(list)

# list.pop(4) # remove element at that index
# print(list)

# del list[3:6] # remove more than one element
# print(list)


# list.extend(["Divya", 4, 8.76, 3+5j, {1,3,5,6}])
# print(list)

# a = list.index("Sidhi")
# print(a)
# list[1] = "Siddhi"
# print(list)



# # set can not store another set inside it because set itself is mutable but it's elements are not.

# a = float(input("Enter a float val: "))
# print(a)
# print(a*2)

# print(f"The number is: {a:.2f}")
# print(f"The number is: {a:.4f}")



# l2 = [2.67, 56, 78, "hgt", "uhjn jn", 98.07, 97678 ]
 
# a = l2.index("hgt")
# l2[a] = "akshu"
# print(l2)


# sen = "Hi, i'm a sentence"
# a = sen.split()
# print(a)

# a = "Akanksha"
# b = list(a)
# print(b)


# # Tuples

# a = (10,20,20,30,40)   # tuple allows duplicate values and it is ordered.

# print(a)
# print(type(a))

# b = (1,)  # if there is only one element in tup we have to put a comma after that otherwise it will take it as str, int, float etc.
# print(b)
# print(type(b))


# a = (20, 30, 10, 30, 40) # tuple me mutability 
# b = list(a)
# b[2] = 100
# c = tuple(b)
# print(c)

# # tup itself is immutable but elements of tup are mutable.

# d = tuple() # empty tuple
# print(type(d))

# e = () # empty tuple
# print(type(e))


# Dictionary = Data of dict will store in the pair of 'key' : 'value'.  
# Key should be unique
# keys can be int, str, tup, float, complex.

# dict = {}
# print(type(dict))

# d1 = {
#     1:"abc",
#     2:"xyz",
#     3:"pyq"
# }

# print(d1)

# d1[4] = "fgh"
# print(d1)

# d2 = {(1,2,3):80, (4,5):75}

# print(d1+d2)

# # d4 = dict(ab=80,ac=30)


# a = dict([(1,"abc", 2,"cde"),(2,"sdf")])
# print(a)
# print(type(a))


# a = int(input())
# b = int(input())

# c = a%10
# d = a//10
# e = c**2*d**2

# f = b%10
# g = b//10
# h = f**2*g**2

# i = e-h

# if(i<0):
#     print("N")
# elif(i>0):
#     print("P")
# else:
#     print("Z")




# a = ""
# if a:
#     print(a)
# print("Akshu")

# a = int(input())

# if a == 1:
#     print("Sunday")
# elif a==2:
#     print("Monday")
# elif a==3:
#     print("Tuesday")
# elif a==4:
#     print("Wednesday")
# elif a==5:
#     print("Thrusday")
# elif a==6:
#     print("Friday")
# elif a==7:
#     print("Saturday")
# elif a>7:
#     print("invalid")


# a = 20 
# while a<=50:
#     print(a)
#     a+=2
# print("End of loop")   

# a = 20
# while a<=50:
#     if(a%2==0):
#         print(a)
#     a+=1
# print("End of loop")

# num = int(input("Enter a number: "))

# match num:
#     case 1|3|5|7|8|10|12:
#         print("31")
#     case 2:
#         print("28 or 29")
#     case 4|6|9|11:
#         print("30") 


# a = int(input("Enter a number: "))
# if a%2==0 and a%3==0:
#     print("divisible by 6")
# else:
#     print("not divisible by 6")



# a = input()
# b = a[-1]
# if b.isdigit():
#     print("digit")
# elif b.isalpha():
#     print("alphabet")
# else:
#     print("invalid")    




# registration_number = int(input("Enter your registration number: "))
# a = [2,3,4,5,6,7,8,9]
# if registration_number<=3:
#     print("sorry competition is for students with composite registration numbers only.")
# else:
#     a = [2,3,4,5,6,7,8,9]
#     for i in a:
#         if 


# a = input("str1: ")
# b = input("str2: ")

# if b in a:
#     print(b, "in", a,":", b in a)
# else:
#     print(b, "not in", a,":", b in a)
    

# a = "result"

# if keyword.iskeyword(a):
#     print(a)

# a = int(input("Enter a number: "))

# if a%2==0 and a%3==0:
#     print("It is divisible by 6.")
# else:
#     print("It is not divisible by 6.")


# a = input()
# b = a[-1]

# if b.isdigit():
#     print("digit")
# elif b.isalpha():
#     print("alphabet")
# else:
#     print("invalid")

# a = int(input("Enter the year: "))

# if a%100==0 and a%400==0:
#     print("It is a leap year.")
# elif a%100!=0 and a%4==0:
#     print("It is a leap year.")
# else:
#     print("It is not a leap year.")


a = input("Enter 4 digit number: ")
b = a[-1]
if b:
    a.replace("e")
    print(a)
else:
    print(a)







    