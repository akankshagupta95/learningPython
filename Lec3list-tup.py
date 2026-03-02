# # Lists in Python:- A build-in data type that stores set of values. It can store elements of different types(int, str, float, etc.)
 
# marks = [94.4, 87.5, 95.2, 66, 43]
# print(marks)
# print(type(marks))
# print(len(marks))
# print(marks[0])
# print(marks[1])

# student = ["Akanksha", 99, 20, "U.P"]
# print(student)
# print(type(student))

# str = "Hello"
# print(str[0])
# str[0] = "y" # So, basically str doesn't allow to change the value after assigning the one by indexing but list do....
# # We can say 'Mutation' is allowed in lists but not in string.
# student = ["Akanksha", 99, 20, "U.P"]
# student[0] = "Akshu"
# print(student)

# marks = [99, 87.5, 76.3, 68.9, 76.9]

# print(marks[1:4])
# print(marks[:3])
# print(marks[:])
# print(marks[3:len(marks)])
# print(marks[-5:-1])
# print(marks[-5:len(marks)])

# # List Methods 

list = [2, 1, 3]
# list.pop()
# print(list)
# # 1.
# (list.append(4))    # list.append(4) = adds one element at the end.
# print(list)

# # 2.
# list1 = [2, 1, 3]
# list1.sort()    # list.sort() = arrange in ascending order.  
# print(list1)

# list2 = ["banana", "orange", "apple", "pineapple"]
# list2.sort()
# print(list2)

# # 3.
# list1 = [2, 1, 3]
# list1.sort(reverse = True)    # list.sort(reverse = True) = arrange in descending order.
# print(list1)

# list2 = ["banana", "orange", "apple", "pineapple"]
# list2.sort(reverse = True)
# print(list2)

# # 4.
# list.reverse()     # list.reverse = reverse the list.
# print(list)

# # 5.
# list.insert(2,5)      # list.insert(index,element), jis index pr element insert krna h phle wo likho fir element.
# print(list) 

# # 6.
# list.remove(3) #removes first occurence of element whatever is inserted in ().
# print(list)

# # 7.
# list.pop(2)   # removes element at the given index.
# print(list)

# 8.
a = list.index(3)
print(a)

# # Tuples in Python = 

# tup = (2, 1, 3, 1)
# print(type(tup))
# print(tup[0])

# tup = ()
# print(tup)
# print(type(tup))

# tup = (1,) # we use comma(,) after the element when there is single element in tuple so that python takes that elements as tuple not as int or float. but when there is more elements, it is optional to use a comma in the last. 
# print(tup)
# print(type(tup))

# tup = (2, 1, 3, 1,)

# # 1.
# print(tup.index(2))      # Element ka index batata h, () element ko ishme insert krte h.

# # 2.
# print(tup.count(1))     # Count the no. of elements in the tup, () element ko ishme insert krte h.



