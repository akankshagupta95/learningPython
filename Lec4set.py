# Set = Set is the collection of the unordered items. Each element in the set must be unique and immutable.
# Set itself is mutable but it's elements are not. 
# Set can contain different data type :- Boolean, str, int, float, tup. 
# Set cann't contain another set, dictionary and list because all of these are mutable.
# Repetation is not allowed in set, if we include any element more than once in a set then the output will not include that repeted val. .

collection = {1,2,3,4,"hello","world",3,2,9,7,"world"}
print(collection)
print(type(collection))
print(len(collection)) # Ignores the duplicate values.

null_set = set() # this is an empty set syntax.
print(type(null_set))

null_dict = {} # this is an empty dictionary syntax.
print(type(null_dict))


# Set Methods

collection = set()

collection.add("Nandini") # Add elements in set.
collection.add(2)
collection.add(1)
collection.add((2,5,8,9))
print(collection)


collection = {(2, 5, 8, 9), 1, 2, 'Nandini'}
collection.remove(1) # Remove elements from set. 
print(collection)
# collection.remove(7) # It will give the key error because this is not an element of set.

collection = {(2, 5, 8, 9), 1, 2, 'Nandini'}
collection.clear() # Make the set empty
print(collection)


# Unhasable type :- koi bhi ek element remove kr dega.

collection = {(2, 5, 8, 9), 1, 2, 'Nandini'}
print(collection.pop())
print(collection.pop())


# Union and intersection of set = maths me jaise set ka union aur intersection hota tha n waise hi yha bhi hota h. 

set1 = {1, 2, 3}
set2 = {2, 3, 4}

print(set1.union(set2)) # maths me jaise set ka union hota tha n waise hi
print(set1)
print(set2)

print(set1.intersection(set2))