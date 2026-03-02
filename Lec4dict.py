# # Dictionary = Dictionaries are used to store data in key:value pairs. They are ordered, mutable and don't allow duplicate keys but values can be duplicate.

# info = {
#     "key" : "value", 
#     "name" : "Akshu",
#     "subjects" : ["Python", "Maths", "Drawing", "Physics", "HTML", "Computing"],
#     "topics" : ("dictionary", "set"),
#     "learninhg" : "Python",
#     "qualification":{10, 12, "College"},
#     "names":{
#         "name1":"aka",
#         "name2":"sha",
#         "name3":"nk"
#     },
#     "age" : 20,
#     "is_adult" : True,
#     "marks" : 99.99,
# }

# print(info)

# # NOTE : Values can store all data types but key can't store list and dictionary.

# print(type(info))
# print(info["name"])
# print(info["names"]["name1"])
# print(info["subjects"])
# print(info["age"])
# print(info["topics"])

# # For changing any value:  
# info["name"] = "Akanksha"
# info["surname"] = "Gupta" # For adding something.
# print(info)

# # we can create null dictionary and then add something to it by following method: 
# null_dict = {} 
# null_dict["name"] = "AkankshaGupta" # Adding in dict. 
# print(null_dict)

# # Nesting in dictionary: dictionary ke andar dictionary.

# student = {
#     "name" : "Akshu",
#     "subjects" : {
#         "physics" : 96,
#         "maths" : 90,
#         "sst" : 97, 
#         },
#     "age" : 20
# }

# print(student)
# print(student["subjects"])
# print(student["name"])
# print(student["subjects"]["maths"])

# # Dictionary methods : 

# student = {
#     "name" : "Akshu",
#     "subjects" : {
#         "physics" : 96,
#         "maths" : 90,
#         "sst" : 97, 
#         },
#     "age" : 20,
#     "address" : "Punjab",
# }

# # 1. dict.keys() = return all keys
# print(student.keys())
# print(student["subjects"].keys())

# print(list(student.keys())) # typecaste the dictionary in list
# print(list(student)) 
# print(info)

# print(list(info))

# print(info.keys())

# print(list(info.keys()))

# print(info.values())

# print(list(info.values()))


# print(len(student)) # total no. of main keys (not the nested key).
# print(len(list(student)))


# # 2. dict.values = return all values

# print(student.values())
# print(student["subjects"].values())
# print(list(student.values()))
# print(list(student["subjects"]))
# print(len(student["subjects"].values()))
# print(len(student.values()))

# # 3. dict.items = return all (key,val) pairs as tuples.

# student["qualification"] = "12th"
# print(student.items())
# print(list(student.items()))
# print(len(student.items()))

# print(student["subjects"].items())
# print(list(student["subjects"].items()))
# print(len(student["subjects"].items()))

# print(student)

# pairs = list(student.items())
# print(pairs[0])
# print(pairs[3])


# # 4. dict.get(key) = return the value of respective key 

# print(student.get("name"))  # dict.get("student") = if we write the other key which is not in the dict then it will give None. 
# print(student["subjects"].get("physics"))
# print(student["name"])   # dict["key"] = if we write the other key which is not in the dict then it will give error .

# Difference kya h dict.get(key) and dict["key"] me ???????????
# ab maan lo ham bahot bada code likhe h koi project ke liye, toh usme agr kahi error aa rha h aur ham usme dict.get("wrong_key") use kiye h toh pta nhi chalega ki error kha deraa h kyoki ye toh bass none return krta h, ishliye ham dict["wrong_key"] ka use krte h taaki jaha error ho ushke baad code hi kaam nhi krega. you can understand it by folowing examples

# # example1 
# student = {
#     "name" : "Akshu",
#     "subjects" : {
#         "physics" : 96,
#         "maths" : 90,
#         "sst" : 97, 
#         },
#     "age" : 20,
#     "address" : "Punjab",
# }


# print("hi")
# print("welcome to my home")
# print(student["name"])
# print("we are here")
# print("to")
# print("celebrate")
# print("chhath puja")
# a = 2
# b = 3
# print("c = ",a+b)

# # example2 
# student = {
#     "name" : "Akshu",
#     "subjects" : {
#         "physics" : 96,
#         "maths" : 90,
#         "sst" : 97, 
#         },
#     "age" : 20,
#     "address" : "Punjab",
# }


# print("hi")
# print("welcome to my home")
# print(student.get("name1"))
# print("we are here")
# print("to")
# print("celebrate")
# print("chhath puja")
# a = 2
# b = 3
# print("c = ", a+b) 

# # NOTE : lekin jo error deraa h ushke baad k code kaam krna band kr de rhe h wo acchi baat nhi h, ishliye dist.get("key") badhiya h.

# # 5. dict.update({"key" : "val"})


# student["city"] = "phagwara" # ishse ham ek baar me bas ek hi key:val add kr skte h
# print(student)
# new_dict = {"city" : "Lucknow", "state" : "U.P.", "profession" : "Engineer", }
# student.update(new_dict) #ishse ham ek baar me bahot saare key:val ad kr skte h.
# print(student)






# import keyword
# print(keyword.kwlist)













