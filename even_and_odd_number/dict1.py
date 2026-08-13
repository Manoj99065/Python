# ram={
#    "1":"44",
#    "5":"25",
#    "88":"33",
#    "23":"66",
#    "33":"23"
# }
# # print(ram)
# r=sorted(ram.items(),reverse=True)
# print(r)


# #write a python program to add a key in the dictionary
# ram={
#    "4":"23",
#    "6":"234",
#    "9":"22",
#    "99":"65"
# }
# ram.update({"100":"55"})
# print(ram)

## write a python program to concatenate the following dictionary to create a new dictionary
# sam={
#    "1":"33",
#    "6":"22",
#    "8":"99"}
# ram={
#    "5":"33",
#    "9":"44",
#    "10":"88",
# }
# # print(ram,sam)
# sam.update(ram)
# print(sam)

# # write a python program to check given key are present in the dictionary
# ram={
#    "1":"33",
#    "8":"4",
#    "0":"99",
#    "2":"89",
# }
# # print(ram)
# # for i in range(len(ram)):
#    # print(i)
#    # if()
# x=int(input("Enter the value of ram = "))
# x=str(x)
# for i in ram:
#  if(x in i):
#    print(i,ram[i])
# #  else:
# #     print("this number are not present in the dictionary = ")


# write a python program to itreate over python program in dict using loop
# dic={
#    "2":"53",
#    "3":"88",
#    "5":"22",
#    '22':'01'
# }
# for i in dic:
#    print(i,"=",dic[i])

## write a python program number is multiply those number which is uses in this
# dic={}
# for i in range(10):
#    # print(i)
#    s=i*i
#    # print(s)
#    dic.update({i:s})
# print(dic)

## write a python program to sum of all the dictionary
# ram={
#    "1":"34",
#    "6":"99",
#    "9":"11",
#    "10":"15",
#    "11":"99"
# }
# count=0
# for i in ram:
#    s=ram[i]
#    s=int(s)
#    count=s+count
# print(count)


## write a python program to remove a key from the dictionary
# ram={
#    "2":"22",
#    "8":"88",
#    "2":"99",
#    "4":"10"
# }
# ram.pop("2")
# print(ram)
# del ram["2"]
# print(ram)
# ram.clear()
# print(ram)


# # write a python program to map a two list in the dictionary
# ram={}
# lis=[33,44,54,654,34]
# raja=[34,3,43,4,34,543]

# li={}
# ra={}
# for i in range(len(lis)):
#    # print(i,lis[i])
#    li.update({i:lis[i]})
# # print(ram)
# for j in range(len(raja)):
#    ra.update({j:raja[j]})
# ra.update(li)
# print(ra)
# s={}
# li=[34,345,34,6,54365,3]
# ra=[445,3,454,44,543,67]
# ra.append(li)
# s.update({ra})
# print(s)


# # write a python program to sort a dictitionary
# ram={
#    "1":"33",
#    "9":"99",
#    "7":"88",
#    "2":"44",
#    "0":"98",
# }
# s=sorted(ram.items())
# s=sorted(ram.items(),reverse=True)
# print(s)


# ## write a python program to get maximum and minimum number in the list
# s={
#    "1":"88",
#    "4":"99",
#    "2":"44",
#    "7":"32",
#    "82":"77",
# }

# # r=0
# # for i in s:
# #    k=int(s[i])
# #    if k>r:
# #       r=k
# # print("The smallest number in the dictionary is = ", r)

# r=9999999999999999999999
# for i in s:
#    k=int(s[i])
#    # k=(s[i])
#    if k < r:
#       r=k
# print("The smallest number in the dictionary is = ",r)


## write a python program for remove duplicate from the dictionary
# r={
#    "1":"88",
#    "2":"99",
#    "6":"98",
#    "7":"56",
#    "11":"94",
#    "82":"99",
# }
# s={}
# for i in r:
#    k=r[i]
#    k=int(k)
#    # k=list(k)
# for k in not s:
#    s.update(k)
# print(s)



# ##  write a python program to check the dictionary is empty or not
# s={
#    "1":"3",
#    "2":"8",
#    "3":"88",
#    "5":"99",
#    "77":"98",
# }
# if s is " ":
#    print("The s is empty")
# else:
#    print("The s in not empty")


## Write a python program to combine two dictionary by adding values for common keys.
# d={
#    "a":"100",
#    "b":"200",
#    "c":"300",
# }
# d1={
#    "a":"300",
#    "b":"200",
#    "d":"400",
# }



# # Write a python program to print all distinct values in a dictionary
# s=[{"v":"s001"},{"v":"s002"},{"vi":"s001"},{"vi":"s005"},{"vii":"s005"},{"v":"s009"},{"viii":"s009"}]
# # s=dict (s)
# d={}
# for i in s:
#    if d is not i:
#       d.update(s)
# print(d)

# # write a python program to find the highest 3 values of corresponding keys in a dictionary
# di={
#    "13":"2",
#    "41":"1",
#    "8":"21",
#    "1":"90",
#    "6":"2",
# }

# ### s=sorted(di, key=di.get, reverse=True)
# s=sorted(di,key=di.get,reverse=True)
# for i in range(3):
#     print(s[i])



# write a python program to count the values associated with a key in a dictionary.


## write a python program to convert a nested list into dictionary of keys.
# li=[213,44,54,5,4565,43,4,5,44,3,3,455,54]
# kr={
#    "ram":{
#    }
# }
# for i in range(len(li)):
#    k=str(li[i])
#    kr.update({i:k})
# print(kr)




# write a python program to get the key and value and item in a dictionary
# ram={
#    "1":"11",
#    "2":"22",
#    "3":"33",
#    "4":"44",
#    "5":"55",
# }
# print(ram.keys())
# print(ram.values())
# print(ram)
# print(ram.items())


## write a python program to check a multiple keys in a dictionary
# ram={
#    "1":"22",
#    "2":"23",
#    "3":"24",
#    "41":"88",
# }
# for i in range(len(ram)):
#    s=i
# if(s>0):
#       print("multiple keys are exist in the dictionary = ")
# else:
#       print("multiple keys area not exist in the keys =")




