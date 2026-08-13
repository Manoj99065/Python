# tup=("ram",23,53.2,True)
# print(tup)

# # SUM OF TUPLE
# ram=(32,53,653,663,63)
# count=0
# for i in ram:
#    count=count+i
# print(count)

# # Sort of tuple
# tup=(34,52,23,554,2,65454,43,2)
# tup1=list(tup)
# tup1.sort()
# print(tup1)


## sum of tuple
# tup=(43,22,46,53,31,4,5)
# li=list(tup)
# s=0
# for i in li:
#    s=s+i
# print(s)
# li1=sum(li)
# print(li1)


# change the first value with last value
# li=(32,532,43,13,234,543,2,42)
# li=list(li)
# list=[]
# print("old output",li)
# list1=[]
# ram1=()
# # for i in list:
# list.append(li[0])
# li.remove(li[0])
# #/ṇ print(li)
# list1.append(li[-1])
# li.remove(li[-1])
# ram=(list1+li+list)
# # print(ram)
# ram1=tuple(ram)
# print(ram1)


# tup=(12,4,345,64,543,654,654,44,65)
# li=list(tup)
# li[0],li[-1]=li[-1],li[0]
# # print(li)
# li=tuple(li)
# print(li)





# ram.sort()
# print(ram)

# write a python program to replace a last elements in a tuple
# tup=((32,442,221),(34,23,534),(325,532,325))
# li=list(tup)
# # print(type(li))
# # print(li)
# # print([t[:-1]+(100,)for t in tup])
# for i in range(len(li)):
#    li[i]=list(li[i])
#    li[i][-1]=100
#    # print(type(li))
# print(li)
# # break:
# for k in list:
#   if(k== list(i)):
         
#          # list1=[]
#          list.append(list1)
#          list.remove(list(i))
#          print(list1)
         
         

## 
# list=[32,534,632,5,2343,24]
# print(list[2])





## write a python program to remove empty tuple in the list:
# ram=((),("ram"),(),(""),("ramj"),("radha"))
# raja=list(ram)
# for i in raja:
#    if i is () in raja:
#       raja.remove(())
# print(raja)


# write a python program to create a tuple and print one item
# tup=(24,53,535,2,43,543,76,5,5,4,3)
# raja=list(tup)
# print(tup[0])


# #write a program to add a item in a tuple
# tup=(34,23,535,63)
# tup=list(tup)
# tup.append(38)
# print(tup)

# write a program to convert a string into tuple
# tup=(1,2)
# t=list(tup)
# tup1=str(t)

# print(type(tup1),tup1,len(tup1))

# for i in range(len(tup1)):
#    print(i)
# ram=(len(tup1))
# print(ram)
# print(tup1)# ram=[]
# ram.append(tup)
# print(tup)


# write a python program to create a  colon of a tuple
# tup=(23,43,543,54,653,64)
# li=tup
# print(li)


## write a program to find repeated item in a tuple
# li=(43,54,22,1,11,35,33,211,1,1)
# li=list(li)
# li.sort()
# # print(li)
# # s=(max(li))
# # print(s)
# s=0
# for i in range(len(li)):

# write a python program to print to check whether an element exict within a tuple
# li=(1,4,3,5,2,5,76,765,3,10)
# li=list(li)


# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
# print(thislist[::-1])


# thislist = ["apple", "banana", "cherry"]
# thislist[1] = "blackcurrant"
# print(thislist)


# ## write a python program convert a list into tuple
# li=[32,549,34,"ram",24,"raja","Maharana",54,32]
# li=tuple(li)
# print(li)


## write a program  to remove a item from the list
# li=(3,533,543,64,236,33,5)
# li=list(li)
# li.remove(533)
# print(li)


## write a program to a slice a tuple
# li=(34,23,53,6,5,75,342,654)
# print(li[3:7])

# ## write a python program to find the index of an item in a tuple
# list=(345,245,2352,353,6544)
# print(list[1])


## write a python program to find the length of tuple
# ram=(345,24,54,5,436,543)
# print(len(ram))


## write a python program to convert a  tuple to a dictionary




## write a python program to unzip a list of tuples into individul lists.



# ## write a python program to print a tuple with string formatting
# tup=(100,3200,422)
# tup=str(tup)
# print(type(tup))



## write a python a program to replace a last element in the list
# li=((32,45,65,32),(53,23,555,53),(34,53,532,5))
# li=list(li)
# # print(type(li))
# # print(type(li))
# for i in range(len(li)):
#    li[i]=list(li[i])
#    li[i][3]=100
# print(li)
#    # print(type(li))
#    # print(li[i])
#    # li[i][3]=100
   # # print(li[i])
   # print(li)


# # write a program to print repeated item in the tuple
# tup=(32,53,52,34,677,64,334,22,45,64,65,67)
# li=list(tup)
# count=0
# temp=0
# index=0
# for i in range(len(li)):
#    # print(li[i])
#    temp=li.count(li[i])
#    if(temp>count):
#       count=temp
#       index=i
# # mostFrequantNumber(list[l])
# mostFrequentNumber=li[index]
# print("THe number is mostly come in the list ",mostFrequentNumber)
# print("item frequant in the list time = ",count)


## write a program to print repeated item in the tuple
tup=(32,32,56,4,64,423,43,4,32,32,32,32)
tup=list(tup)
count=0
rad=0
index=0
for i in range(len(tup)):
   # print(tup[i])
   rad=tup.count(tup[i])
   if(rad>count):
    count=rad
    index=i
# mostFrequentNumber=(tup[i])
R=mostFrequentNumber=(tup[i])
print("The most frequant number in the list is = ",R)
print("ram is iteraete in the list = ",count)












## write a python program to reverse a tuple
# tup=[2,43,54,665,4,6]
# print(tup[::-1])

