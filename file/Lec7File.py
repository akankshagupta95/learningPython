# f = open("Lec7File.txt", "r")
# data = f.read()
# # data = f.read(5)
# # data = f.read(40)
# print(data)
# print(type(data))
# line1 = f.readline()
# print(line1)
# line2 = f.readline()
# print(line2)
# line3 = f.readline()
# print(line3)

# f.close()

# NOTE: Uper wala code uncomment kro ton nice wala comment kr do.


# f = open("Lec7File.txt", "w")
# f.write("Hi my name is Akanksha Gupta")

# f = open("Lec7File.txt", "a")
# f.write("\nMeet me at the bank.")

# f.close()


# f = open("Sample.txt", "w")
# f.write("Hi my name is Akanksha Gupta")

# f = open("Sample.txt", "a")
# f.write("\nMeet me at the bank.")

# f.close()

# f = open("file/demo.txt", "r+")
# f.write("abc")
# print(f.read())
# f.close()

# f = open("file/demo.txt", "w+")
# print(f.read())
# f.write("abc")
# f.close()

# f = open("file/demo.txt", "a+")
# f.write("abc")
# print(f.read())
# f.close()


# with open("file/demo.txt", "r") as f:
#     data = f.read()
#     print(data)

# with open("file/demo.txt", "w") as f:
#     f.write("I am learning python from apna college.")


# import os 

# os.remove("file/demo.txt")