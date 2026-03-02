# Variables (3)
# Declare a variable age and assign your age to it. Then print its type.
# What happens if you try to use a variable before assigning a value? Give a short code example and the expected error.
# Write code that swaps two variables a and b without using a third variable.


# Datatypes (4)
# List four built-in immutable and four mutable data types in Python.
# Write a code snippet to check whether a value is an integer, float, or string.
# What is the difference between None, 0, and "" (empty string)? Provide examples where each might be used.
# Given x = 5.0, convert it to an integer and explain what happens to the value.


# Identifier (2)
# What are the rules for valid Python identifiers? Give three valid and three invalid examples.
# Explain the difference between a variable name and a reserved keyword. How can you check the list of keywords programmatically?


# Operators (5)
# What is the difference between / and // operators? Give code examples.
# Explain the difference between == and is with examples.
# Show how the in operator works with strings and lists.
# Write a small program that uses bitwise operators to check if a number is even.
# Demonstrate operator precedence with an expression that mixes +, *, and **.


# Typecasting (3)
# Convert the string "123" to an integer and add 7.
# Convert a float 3.7 to an integer and explain rounding/truncation.
# Show how to convert a list of numeric strings ["1","2","3"] into a list of integers using a comprehension.


# Input (3)
# Write a program that asks the user for their name and prints Hello, <name>!.
# Ask the user for a number (as input), convert it to int, and print whether it is positive, negative, or zero.
# How do you read multiple values from a single input line (space-separated) and store them as integers? Provide code.


# Strings (11)
# Reverse the string "Python" without using built-in reversed() (use slicing).
# Count vowels in a string input by the user.
# Remove all whitespace from a string.
# Check if a string is a palindrome (ignore case and spaces).
# Replace every occurrence of "cat" with "dog" in a string.
# Split a sentence into words and print the longest word.
# Given "a;b;c", split by ";" and join with ",".
# Show how to format: name="Alex", age=20 into "Alex is 20 years old" using f-strings.
# Demonstrate raw strings — when are they useful? Show an example with \n.
# Extract the file extension from a filename string (e.g., "report.pdf" -> "pdf").
# Find the index of the second occurrence of a substring in a string.


# Concatenation (2)
# Concatenate three strings s1, s2, s3 using + and using join. Show both.
# Efficiently concatenate a list of 1000 small strings — what method is recommended and why?
# Indexing (3)
# Given s = "abcdef", what is s[-1], s[2:5], and s[:3]? Explain.
# Write code to get every second character from a string.
# How can you safely access the i-th character of a string without throwing an exception if i is out of range?


# List (11)
# Create a list of squares for numbers 1 to 10 using a list comprehension.
# Given a = [1,2,3], demonstrate append, extend, and insert and explain differences.
# Remove duplicates from a list while preserving order.
# Flatten a list of lists [[1,2],[3,4],[5]] into [1,2,3,4,5].
# Sort a list of tuples by the second element.
# Given a list of strings, sort them by length.
# How do you copy a list? Show a shallow copy and explain when it matters.
# Rotate a list to the right by k positions (in-place if possible).
# Use list slicing to reverse a list.
# Write code to find the second largest number in a list.
# Given a list of integers, separate even and odd numbers into two lists.


# Tuple (4)
# Explain tuple immutability with an example showing what fails when you try to modify it.
# When would you choose a tuple over a list? Give two practical examples.
# Unpack a tuple (1,2,3) into variables and demonstrate ignoring the middle value.
# Convert a list to a tuple and back; explain why you might do this.


# Dictionary (11)
# Create a dictionary mapping student names to scores, then print the name with the highest score.
# How do you safely fetch a value for a key that might not exist? Show get() with a default.
# Demonstrate dictionary comprehension to create {i: i*i for i in range(1,6)}.
# Merge two dictionaries (Python 3.9+ and older approaches).
# Count frequency of words in a string using a dictionary.
# Invert a dictionary mapping (values to lists of keys) handling non-unique values.
# Remove a key from a dictionary and return its value. What happens if the key is absent?
# Iterate over keys and values — show three different methods.
# Serialize a dictionary to JSON and deserialize it back; show code.
# Explain shallow vs deep copy for dictionaries that contain mutable values.
# Given nested dictionaries, write code to access a deeply nested value safely.


# Set (4)
# Create a set from a list and explain what changes.
# Demonstrate set union, intersection, difference with examples.
# Show how to check for subset/superset relationships.
# Explain why sets cannot contain mutable types (like lists) with an example.


# Loops (9)
# Write a for loop to print numbers 1 to 10.
# Use a while loop to compute the factorial of a number.
# Use enumerate() to print index and value for a list.
# Break out of nested loops when a condition is met (show a pattern using flags or exceptions).
# Use zip() to iterate over two lists in parallel.
# Create a loop that skips even numbers using continue.
# Explain else clause on loops and give an example where it runs and where it doesn't.
# Write a loop that builds a list of prime numbers up to n.
# Demonstrate list comprehension with an if condition (filtering).


# Functions (7)
# Define a function with default parameters and show overriding defaults.
# Explain *args and **kwargs with examples.
# Write a function that returns multiple values and show how to capture them.
# Show a lambda function that doubles input and use it in map.
# Demonstrate a decorator that logs function execution time (simple print-based).
# Explain variable scope: local vs global. Show how to modify a global variable inside a function.
# Write a function to validate if an argument is a list of integers; raise TypeError otherwise.


# Recursion (4)
# Write a recursive function to compute the nth Fibonacci number (naïve version).
# Solve sum of digits of a positive integer using recursion.
# Write a recursive function to reverse a string.
# Explain recursion depth and show how to handle large recursion safely (mention iterative alternative or sys.setrecursionlimit caution).


# OOP (9)
# Define a Person class with name and age, and a method greet() that prints a greeting.
# Explain __init__, self, and how instance attributes differ from class attributes.
# Implement inheritance: create Student(Person) with an additional roll_no attribute.
# Show method overriding with a subclass and how to call the parent method using super().
# Implement __str__ and __repr__ for a class and explain the difference.
# Demonstrate property getters and setters using @property for an attribute salary that must be non-negative.
# Explain and implement a classmethod and a staticmethod — show use-cases for each.
# Create a simple Singleton pattern in Python and explain pros/cons.
# Show how to make an object iterable by implementing __iter__ and __next__.


# File (5)
# Write code to read a text file line by line and print lines with more than 40 characters.
# Show how to write a list of strings to a file, one per line, using a with block.
# Demonstrate appending to a file vs overwriting it.
# Read a CSV file (comma-separated) and convert it into a list of dictionaries (assume header in first row).
# Explain how to handle file exceptions (e.g., file not found) and show a try/except/finally example when working with files.