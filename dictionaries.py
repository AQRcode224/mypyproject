#Dictionaries 
student = {
     "name" : "korde",
     "age" :  25,
     "colour" : "orange"
}

student2 = dict(name="korede",age=22,colour="blue")
print(student)
print(student2)
print(type(student))
print(len(student2))

#acess items 
print(student["name"])
print(student.get("colour"))

#list all keys 
print(student.keys())

#list all values 
print(student.values())

# list key/value piars as tuple 
print(student.items())

#verify a key in exit 
print("name" in student)
print("name" in student2)

#change value 
student["name"] = "Adebisi"
student.update({"animal" : "lion"})
print(student)

#remove item 
student.pop(("name"))
print(student)

student["car"] ="jeep"
print(student)

print(student.popitem())
print(student)

#delete and clear 
student["car"] = "jeep"
del student["car"]
print(student)

student2.clear()
print(student2)

del student2

#Copy dictionaries 
student3 = student.copy()
student3["Gun"] = "AK47"
print(student)
print(student3)

#Nested dictionaries 
member1 = {
    "name":"plant",
    "instrument": "vicals"

}
member2 = {
   "name": "page",
   "instrument": "guitar"

}
band = {
   "member1" : member1,
   "member2": member2
}
print(band)
print(band["member1"]["name"])

#set 

num = {1,2,3,4}
num2 = set((1,2,3,4))

print(num)
print(num2)
print(type(num))
print(len(num))

#no duplicate allow 
nums = {1,2,2,3,4}
print(nums)

#True is a dupe of 1 ,False is a dupe of zero 
nums = {1, True,2,False,3,4,0 }
print(nums)

#check if a value is in a set 
print(2 in nums)

#But you cannot refer to an element in the set with an index position or a key 

#add a new element to a set 

nums.add(8)
print(nums)

# Add elemnt from one set to another 
morenums = {5,6,7}
nums.update(morenums)
print(nums)

#you can update with list tuple and dictionaries too 

#merge two set to create a new set 
one = {1,2,3,4}
two = {5,6,7,8}

mynew_set = one.union(two)
print(mynew_set)

#keep only the duplicate set  
one = {1,2,3,4}
two = {2,6,3,1}

one.intersection_update(two)
print(one)

#keep everything except the duplicate 
one = {1,2,3,4}
two = {1,3,5,7}

one.symmetric_difference_update(two)
print(one)
