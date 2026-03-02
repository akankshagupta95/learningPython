# # Ques1
# with open("file/practice.txt", "w") as f:
#     f.write("Hi everyone\nwe are learning File I/O\n")
#     f.write("using Java\nI like programming in Java.")
   

# with open("file/practice.txt", "r") as f:
#     data = f.read()
#     print(data)


# a = data.replace("Java", "python")
# print(a)


# with open("file/practice.txt", "w+") as f:
#     f.write(a)

# if "learning" in a:
#     print("exists")
# else:
#     print("does not exist")

# Ques2
with open("file/practice.txt", "w") as f:
    f.write("Hi, I'm Akshu.\nI'm learning python\nfrom apna college\nlearning is nice.\npython is so good to learning\nas first programming language.")

def check_for_line():
    word = "learning"
    data = True
    line_no = 1
    with open("file/practice.txt", "r") as f:
        while data:
            data = f.readline()
            if word in data:
                print(line_no)
                return
            line_no += 1
    return -1
check_for_line()
# print(check_for_line())

    


     



