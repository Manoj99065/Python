## write a python program to count the number of element in given list.
# def ram(sita):
#    return len(sita)
# ram1=list(map(ram,("apple","banana","sebh")))
# print(ram1)


## using map function addition of two number.
# def ram(sita,radha):
#    return(sita+radha)
# x=list(map(
   # ram,("radah","ram","syam"),("raven","danve","shanve")))
# print(x)

 
 

# ## write a python program to triple all the item in the list.
# ram=[1,2,3,4,5,6,7]
# x=list(map(lambda x:x+x+x,ram))
# print(x)




# write a python function to add three list.
# ram=[1,2,3]
# sita=[2,3,4]
# radha=[3,4,5]
# man=list(map(lambda x,y,z:x+y+z,ram,sita,radha))
# print(man)



# listy fy the list using a function
# ram=["apple","black","blue","ram"]
# print(ram)
# y=list(map(list,ram))
# print(y)


# ram=[10,20,30,40,50,60,70,80,90,100]
# sita=[1,2,3,4,5,6,7,8,9,10]
# # for i in ram:
# # #  for j in sita:
# #    if(i==ram[0]):
# #       print(i)
# #    if(i==ram[1]):
# #       print(i**2)
# #    if(i==ram[2]):
# #       print(i**3)
# #    if(i==ram[3]):
# #       print(i**4)
# #    if(i==ram[4]):
# #       print(i**5)

# # for i in ram:
#    # print(s,end="")
#    # for j in sita:
#    #    s=i
#    #    s=s**j
#    #    print(s,end=" ")
#    # print("")
#       # print(s)
# ram=list(map(lambda x,y:x**y,ram,sita))
# print(ram)




# ## write a python program to create a list and square of the list.
# list1=[1,2,3,4,5,]
# ram=list(map(lambda x:x**2,list1))
# print(ram)



## write a python program convert a given program charcter into uppercase and lowecase.
# ram=["o","j","k","l","m"]
# ram1=list(map(lambda x:x.upper(),ram))
# print(ram1)
# ram2=list(map(lambda y:y.lower(),ram1))
# print(ram2)




# write a python program to convert the charcater into upper and lower case
# def ram(sita):
#    return str(sita).lower(),str(sita).upper()
# ram1={"a","b","d","e","g"}
# ram2=set(map(ram,ram1))
# print(ram2)



##

# def krishn(radha):
#    return radha.upper(),radha.lower()
# ram={"a","b","c","D","G","f"}
# ram1=set(map(krishn,ram))
# print(ram1)


# write a python program to add two given list.
# ram=[1,2,3,4]
# syam=[1,2,4,6]
# sita=list(map(lambda x,y:x+y,ram,syam))
# print(sita)



# ## using function
# class ram:
#    def __init__(self,k,l):
#     self.k=k
#     self.l=l
# def ram1(k,l):
#       # s= list(map(k+l))
#       return k+l,k-l
#       print(s)
# s=[2,3,45]
# t=[3,4,5]
# # ram1(s,t)
# r=list(map(ram1, s,t))
# print(r)
# print(t1)/


# def ram(k,j):
#    print("ruselt is := ")
#    s=list(map(ram(k+j)))
#    print(s)
# s=[3,4,5]
# t=[2,3,5]
# ram(s,t)



# convert list of intiger and tuple of intiger into string
# s=[1,2,34]
# r=(3,4,5)
# j=[]
# for i in s:
#    i=str(i)
#    j.append(i)
# r=list(r)
# for i in r:
#    i=str(i)
#    j.append(i)
# print(j)




## write a python program swapping of two number.
# s=10
# e=2
# # s,e=e,s
# # print(s,e)
# s=s-e
# e=s+e
# s=e-s
# print(s)
# print(e)




###
# yogesh="hii my self yogesh"
# print(yogesh)
# print(yogesh[0])


# age=
# int("this is not child := ")
# ram="madam12"
# ram1=ram[::-1]
# if(ram==ram1):
#    print("yes")
# else:
#    print("This number is not palindron :=")




# # s=7,10,8,11,9,12
# for i in range(7,100):
# #   if(i==100):
#    #   break:
#    print(i)
#    j=i+3
#    print(j)
#    i=i-2
#    # break



# write a python program triple of all the number.
# l=[1,2,3,4,5,6,7]
# for i in l:
#    i=i*3
#    print(i)
   
   
# l=list(map(lambda x: x*3,l))
# print(l)


# #  write a python program to add three list in python.
# num1=[1,22,33,4,55,5]
# num2=[3,4,55,66,67,67]
# num3=[35,5,56,5,45,345]
# l=list(map(lambda x,y,z: x+y+z ,num1,num2,num3 ))
# print(l)




### listyfy the list in the python.
# ram=["ram","sita","radha","rani"]
# r=list(map(list , ram))
# print(r)



## write a python program a list heaving a power given a listfy number.
# ram=[10,20,30,40,50,60,70,80,90]
# r=[1,2,3,4,5,6,7,8,9]
# ram=list(map(lambda x,y: x**y,ram,r))
# print(ram)



## Write a python program to squre of a given element in the list.
# ram=[1,2,3,4]
# for i in ram:
#    print(i**2)


# write a python program to convert all the element into upper and lower case.
# ra=["ram","syam","sita","radha","ram"]
# ram=[]
# # print(ram)
# for i in ra:
#    if(i not in ram):
#       ram.append(i)
# r=list(map(lambda x:x.upper(),ram))
# print(r)
# s=list(map(lambda x:x.lower(),r))
# print(s)
# result=(set(map(r,s)))
# print(result)



## write a python program to add given two list and find the differnce between them.
# def ram(x,y):
#    return x+y,x-y
# ram1=[12,3,4,5,65,6]
# ram2=[34,55,6,4,43,4]
# sita=list(map(ram ,ram1,ram2))
# print(sita)

## write a python program convert given list of integer and tuple of integer into a list of string.
# def ram(x,y):
#    return str(x),str(y)
# ra=[1,2,4,4,543,34,234]
# ram1=(23,34,34,3434,34,45,234)
# ram2=list(map(ram,ram1,ra))
# print(ram2)



## WRITE A PYTHON PROGRAM TO PRINT SQUARE OF GIVEN FABBONACCI SQUANCE.
# def ram(sita):
#    print("fibbonaci squance of the given number =")
#    sita
# ram=0
# # count=0
# s=1
# s8=[]
# for i in range(1,10):
#    print(ram)
#    s8.append(ram)
#    ram1=ram
#    # ram1=ram
#    ram=ram+s
#    # print(ram)
#    s=ram1
# r=[]
# print(s8)
# for i in s8:
#    i=i**2
#    print(i)   
#    r.append(i)
# print(r)



## write a python program to find the ration of same pair in the list.
# def ram2(ram1,syam1):
#    count=0
#    l=[]
#    if(ram1==syam1):
#     count=count+True
#    print(True.count())
#    return count

#    print(count)
#    l.append(count)
#    # print(count)
# ram=[3,4,5,3]
# syam=[2,4,5,3]
# sam=list(map(ram2,ram,syam))
# print(sam)

# ram=[12,3,4,5,4]
# syam=[32,3,3,5,3]
# for i in ram:
#    i=i
#    # print(i)
# for j in syam:
#    j=j
#    # print(j)
# ram=list(map(lambda x,y:x==y,ram,syam))
# count=0
# # if(True in ram):
# count=count+True
# print(count)
# # print(ram)

# ## write a python program to count the same number in the list.
# from operator import eq
# def ram(syam,ram1):
#    result=sum(map(eq,syam,ram1)) 
#    return result
# lis=[23,43,543]
# lit=[23,43,455]
# ram1=ram(lis,lit)
# print(ram1)


## write a python program to interleve two list randomly into another list.
# ram=[23,34,34,34,345]
# syam=[234,45,654,34,345]
# ram1=[]
# # for i in ram:
# #    i=i
# # for j in syam:
# #    j=j
# # # ram1=list(map(lambda x,y:x.append(i)+y.append(j)))

# # print(ram1)
# ram1.append(ram)
# ram1.append(syam)
# print(ram1)



##  write a python program to conver a list into list of list.
# # def ram(syam):
# #    return list(map(list,syam))
# ram1=["red","blue","green"]
# # print(ram)
# # ram(ram1)
# # print(ram1)
# ram2=list(map(list,ram1))
# print(ram2)