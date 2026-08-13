# write a program tho create a set
# set={"ram",34,True,"raja","syam","sant"}
# print(set)
# for i in range(len(set)):
#    print(i)


## write a program to set a item in the set
# set1=set((43,43,2,2,4,"ram","syam","radha"))
# set1.add(88)
# print(set1)

## write a python program to  remove an item from the set
# ram={34,5,324,5543,54,"ram","syam","raja"}
# ram.remove(34)
# print(ram)


#write a python program to remove the item is present in the set
# set={43,54,54,32,653,54}
# del set
# print(set)

# write a python program to differance from set
# set={"yellow","green"}
# set1={"green","pink"}
# r=set.difference(set1)
# print(r)
# r1=set1.difference(set)
# print(r1)

##write a program of symatric differance between them 
# set={34,324,5,345,434}
# set1={345,34554,545,5}
# r=set.symmetric_difference(set1)
# print(r)
# r1=set1.symmetric_difference(set)
# print(r1)

## write a python program to check the subset is an part of set
# a={1,2,3,4,5,9}
# b={1,2,3,4,5}
# print(b.issubset (a))

## write a python program to create a shallow copy of sets
# a={"ram","syam","radha","sita"}
# b={"raja,","rani","syama"}
# a=b.copy()
# print(a)

##write a python program to remove a given elements in the list
# li={2,34,54,65,32}
# li.remove(65)
# print(li)


## write a python program to create  a fogzien set
# forzzenset={45,3,45,54,"arkdfl","ram",45}
# r=frozenset(forzzenset)
# print(r)
# r.(3)
# print(r)


## write a python program to remove the intersection elements of  secound elements with first elements
# set={1,2,3,4}
# set1={2,3,5,6,7,8,}
# # print(set1)
# # print(set)
# set.difference_update(set1)
# # print(set)
# # set1.difference_update(set)
# # print(set1)
# # set1-=set
# # print("this is is a set",set)
# # print("this is a",set1)


## write the python program to find the maximum number in the set and find the frequancy in the set
# set=("ram","ram","raja","sita","syam","sita","santpal","sita")
# count=0
# num=0
# index=0
# for i in range(0,len(set)):
#    num=set.count(set[i])
#    if(num>count):
#       count=num
#       index=i
# s=set[index]
# print("The number is ",s)
# print("the Number is s come",count)




## write a python program to create a  diction in which on to ten elements
# list=[3,453,543,5765,35,34]
# x=frozenset(list)
# print(x)
# print(list)

# write a python program to create a union using python
# set={124,54,654,65,654,32,345,33}
# set1={359,543,43,533,543,554,33,654}
# print(set.union(set1))
## set3=set.update(set1)
##print(set3)

# write a python program to print maximum and minimum value in the set
# set1={2345,3,53,45,100000,34,234,23,5,9876}
# set1=list(set1)
# sum=0
# for i in set:
#    if(i>sum):
#        sum=i
# print(sum)
# s=max(set1)
# print(s)

## write a python program to find the minimum number in set
# set1={34,543,53,4,345,3,56,1}
# sum=9999999999999999999999999999999999
# for i in set1:
#    if(i<sum):
#       sum=i
# print("The number is smallest in the set is = ",sum)


## write a python program to match the second set match with first and compare its value with first and find which value are not match
# set3={1,2,3,4,5,6,7}
# set1={1,2,4,5,7,8,9}
# (set1.difference_update(set3)) and (set3.difference_update(set1))
# print(set1)

# # set3.difference_update(set1)
# print(set3)


## write a python to find the third maximum number in the set data type
set={23,43,543,4565,456,345,34}
set=list(set)
for i in set:
 s=(set[2])
print(s)