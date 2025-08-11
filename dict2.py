dict1 = {'Zara':7, 'Alice': 8, 'Can': 9, 'Peter':12}

print(str(dict1))

dict1List=dict1.keys()
i=0

for member in dict1List:
    print(member,':',dict1[member])
    i=i+1
    
print("以上是dict1里的{}位成员".format(i))



