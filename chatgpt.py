# # Dated - 4th sep.

# # Q10. WAP that
# # i. Takes a string input from the user 
# # ii. Print it's length 
# # iii. Print the first and last character using indexing
# # iv. Stores the string inside a list
# # v. Create a dict with keys "original" and "length" where values are the input string and it's length.


# a = input("enter your name: ")
# print("Length of string = ",len(a))

# if(len(a) > 0):
#     print("First letter of name:",a[0])
#     print("Last letter of name: ",a[-1])
# else:
#     print("You have entered nothing.")    
 
# print("list = ",list(a))

# data = {
#     "Name" : a,
#     "Length of name" : len(a),
# }
# print(data)

# # Q9. Take a string input from the user.
# # i. Print the length of the string
# # ii. Print the middle character (if length is odd)
# # iii. Print the string in reverse using slicing
# # iv. Convert it into a list of characters and print


# city = input("Enter the city: ")
# length = len(city)
# print("Length of city = ", len(city))

# if(length % 2 == 1):
#     mid_index = city[length//2 : length//2 + 1] # Way to print middle character
#     print("middle character: ", mid_index)
# else:
#     print("Even")

# print("Reversed city: ",city[::-1]) # reversing of string


# print("List = ", list(city))


# # Q8. i. Take two words from the user.

# # ii. Concatenate them with a space

# # iii. Print the first letter of the first word and the last letter of the second word

# # iv. Store both words in a dictionary with keys "word1" and "word2"

# name = input("enter your first name: ")
# title = input("enter your title: ")

# full_name = name + " " + title
# print(full_name)

# print(name[0:1])
# print(title[-1])

# dict = {
#     "word1" : name,
#     "word2" : title,
# }
# print(dict)


# # Q7. i. Take a sentence as input.

# # ii. Check if it contains the word "Python" (True/False)

# # iii. Convert the whole sentence to lowercase

# # iv. Split it into words and store them in a list

# sentence = input("enter the sentence: ")

# # checking if the sentence contains the word or not?
# word1 = "python"
# word2 = "Python"

# if(word1 or word2 in sentence.split()):
#     print("Yes, exact word is in sentence.")
# else:
#     print("No, exact word is not in sentence." )


# split = sentence.split() # Splitting sentences into words.
# list = [split]
# print("List = ", list)

# lower_sentence = sentence.lower() # printing sentence in lowercase.
# print(lower_sentence)



# # Q6. i. Take 3 colors from the user and store them in a tuple.
# # ii. Print the first and last color
# # iii. Print the length of the tuple
# # iv. Try to change one element and note what error occurs


# color1 = (input("enter color 1 = "))
# color2 = (input("enter color 2 = "))
# color3 = (input("enter color 3 = "))
# tup = (color1, color2, color3 )
# print("Tuple:", tup)

# print(tup[0])
# print(tup[2])

# print(len(tup))

# # tup.update("color3" == "Black")  #we can not update anything in tuple.



# # Q5. i. Take two integer inputs.
# # ii. Print their sum, difference, product, and quotient
# # iii. Convert their sum to a string and print its last character
# # iv. Store all results inside a dictionary

# a = int(input("enter val 1 : "))
# b = int(input("enter val 2 : "))
# sum = a+b
# print(a + b)
# diff = a - b
# print(a - b)
# multiply = a * b
# print(multiply)
# quo = a % b
# print(quo)


# sum = str(a + b)
# ch = sum[-1]
# print(ch)

# ops = {

# }
# update = {"sum":sum, "diff": diff,"multiply":multiply, "quo":quo}
# ops.update(update)
# print(ops)

# # Q4. Input a string.
# # Print the first 3 and last 3 characters using slicing
# # Store all characters in a list
# # Create a dictionary with "original", "reversed", and "length"

# sis = input("enter your sister's first name: ")

# print("First three ch of her name : ", sis[0:3])
# print("last three ch of her name : ", sis[-3:len(sis)])

# ch = list(sis)
# print(ch)

# dict = {
#     "original":"Nandini",
#     "reversed":"inidnaN",
#     "length":len(sis),
# }
# print(dict)

# # splitting of sentences into words
# a = "I'm a women. I'm 20 now, and now i have to deal with these c people."
# b = a.split()
# print(b)

# # splitting of words into letters
# a = "Akanksha"
# b = list(a)
# print(b)

# #  This is the way to print longest name. 
# # print("longest name is: ", longest_name)


# # Q3. i. Take 5 names from the user and store in a list.
# # ii. Print the longest name (hint: use len())
# # iii. Convert all names to uppercase
# # iv. Join them into a single string separated by commas

# name_list = []
# name_list.append(input("enter name1: "))
# name_list.append(input("enter name2: "))
# name_list.append(input("enter name3: "))
# name_list.append(input("enter name4: "))
# name_list.append(input("enter name5: "))

# print(name_list)

# longest_name = max(name_list, key=len) #

# # Dated - 5th sep.

# # Q2. i. Input a string.
# # ii. Print its first and last characters
# # iii. Store each character in a tuple
# # iv. Create a dictionary with keys "first", "last", "all_chars"


# # Dated - 8 sept

# # Que 1: Write a Python program that:
# # i.⁠ ⁠Takes a string input from the user (e.g. their full name).
# # ii.⁠ ⁠Stores it in a variable and also saves it as a list of characters.
# # iii.⁠ ⁠Print : The length of the string and the first and last character using indexing.

# a = input("Your full name: ")
# b =list(a)
# print(b)



# name = input("Enter your name :")
# len = len(name)

# if(len%2 != 0):
#     mid = name[len//2:len//2+1]
#     print("mid : ", mid)
# else:
#     print("even")




# list = ["Himanshu" ,"Akanksha", "Nandu", "Kashish,", "Dimpal", "Anjali"]

# index = list.index("Nandu")
# print(index)
# list[index] = "Nandini"
# print(list)


# a = [1,2,4,7,3,2,6,4,2,1,8,2,9,0]
# b = a.index(4)
# print(b)





# a = "bvctghjnbvggbj"
# b = list(a)
# print(b)

# a = "huyjdvftgh  mghmj nbg7yhj vyuhbvcdrt hvcd56tyhj ncxdr6ygj . nbvt6yg . jhtyh jngvyh bvgygh jvtygh vyg. cftghn nbcfttjn vtyghj.  hggtyhj "
# b = a.split()
# print(b)



