print("Hello World!")
print("Akanksha is my name.")
print("My age is 20.")
print("Akanksha is my name.","My age is 20.")

print(23)
print(35)
print(23 + 35)

# Variable. (variable = value; a = b; a = variable, b = value(Literals))

name = "Akanksha"
age = 20
price = 25.99
age2 = age

    # NOTE : Agar ham double quotes lgakar koi bhi cheej print ke anadar rakhte hai toh whi print ho jata h

print("My name is :", name)
print("My age is :", age2)
print(price)

# Type of Data Type (variable ki value/types of literals)
print(type(name))   # 1. str = string     ; can be written in single, double or triple quotes.
name1 = 'AG'
name2 = "AG" 
name3 = '''AG'''
print(name1)
print(name2)
print(name3)
print(type(age))    # 2. int = integer.   ; +ve, -ve, 0
print(type(price))  # 3. float = decimal  ; 3.99, 2.5, 6.0 etc
                    # 4. Boolean          ; True or False
                    # 5. None             ; a = None means a ko abhi koi value nhi di gyi h.


#(Rules for) Identifiers - name of the variables.
#    1. Identifiers can be combination of uppercase and lowercase letters, digits or an underscore.    
#    2. An identifier cann't start with a digit. 
#    3. We can't use special symbols like !,@,#,$,% etc in our identifier
#    4. Identifier can be of any length. But if you are a good programmer you should know that variable's name must be simple, short and meaningfull.                   

# Boolean 
age = 23
old =  False
a = None

print(type(age)) #int
print(type(old)) #boolean
print(type(a))   #none


#Keywords = Reserved words in python. Like True, False, None etc.
     # NOTE: Python is a CASE SENSITIVE language. 

# Print Sum 

a = 2
b = 5
sum = a + b
print(sum)

#Comments : By using # we can write single line comment but by using triple quotes ("""    """) we can write multiline comments.
     # shortcut = command + / 

print("Hello, World")
# Hi, I'm a comment.
"""multi-line
comment"""

# Types of Operators - An operator is a symbol that peforms a certain operation b/w operands.

# 1. ARITHMETIC OPERATORS (+,-,*,/,%,**) % - Modulo -> remainder, ** - Power-> exponent

a = 5
b = 2

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)
print(a ** b)
print(a // b) # decimal ke baad nhi dikhata h, keval integers dikhata h.....


# RELATIONAL/COMPARISON OPERATORS ( ==, !=, >, <, >=, <=) == - Equal to, != - Not equal to
       #NOTE: Relational operation always give the ans in True or False

a = 50
b = 20

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

# ASSIGNMENT OPERATORS (=, +=, -=, *=, /=, %=, **=)
num = 5
num += 3
print(num)

# LOGICAL OPERATORS (not, and, or)
      #NOTE: If we write NOT before boolean value, then not operator will change the boolean operator.
# 1. Not operator
a = 50 
b = 30 
print(not (a>b))
print(not (a<b))

# 2. And operator = jab saari values sahi hongi tabhi sahi ans dega.
val1 = True
val2 = True
print(val1 and val2)

# 3. Or operator = koi ek bhi value sahi hoga toh sahi ans de deta h
val1 = True
val2 = False
print(val1 or val2)

# e.g.  
val1 = True
val2 = False
print("And operator :", val1 and val2)
print("Or operator :", val1 or val2)

# Type Conversion = Automatically python convert one type to another data type for fluent work.

a = 2
b = 4.25
sum = a + b    # 2.0 + 4.25, here python automatically converted 2 as a float value although it is a int value.
print(type(a))


# Type Casting = Manually/forcefully a programmer convert one to another data type to make code work. 

a = int("2") # we know that "2" is a str value but forcefully by writing int before "2" we are manage to make it as int value.
b = 4.25
print(type(a))
print(a + b)

a = float("2")
b = 4.25
print(type(a))
print(a + b)

a = int("Akanksha") #it gives error here because only conversible value can be converted by typecasting not a unreal thing.
b = 4.24
print(type(a))

a = 3.29
a = str(a)
print(type(a))

# INPUT in Python: input statement is used to accept values using keyboard to user.

name = input("enter your name: ")
print("welcome ",name) 

age = input("enter your age: ")
print("you entered:",age )

val = input("enter some value: ")
print(type(val), val) 

     # NOTE: Input always gives the str val either you enter str, int or a float val. In the just above val enter all type of data type and you will get to know. That's why we have to typecaste the input everytime, except when we really need str value.

int("5")
val = int(input("enter some val: "))
print(type(val), val)

name = input("enter name: ")
age = int(input("enter age: "))
marks = float(input("enter marks: "))

print("welcome", name)
print("age:", age)
print("marks obtained:", marks)

