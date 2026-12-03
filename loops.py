# value = 1 
# while value < 10:
#     print(value)
#     value+=1 
    
# value = 1 
# while value <= 10:
#     print(value)
#     if value == 5:
#         break 
#     value+=1 

value = 1 
while value <= 10:
    value+=1
    if value == 5:
        continue
    print(value)
else:
    print("value is n0w equal to " + str(value))

#for loop 
name = ["Korede","Adisa","mistura","Ade"]
# for x in name:
#     print(x)

# for s in "koredeadisa":
#  print(s)

for x in name:
    if x == "mistura":
        break 
    print(x)


