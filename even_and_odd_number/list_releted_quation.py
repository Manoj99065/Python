# list=[]
# row=3
# col=4
# z=0
# for i in range(row):
#    ram=[]
#    for j in range(col):
#       ram.append(z)
#       z=z+i
#    z=0
#    list.append(ram)
# print(list)


#write a python program to find a missing  a number from a list







# list=[1,2,3,4,6,9,10,11,12]
# s=1
# for i in list:
#   if(s==i):
#      s=i+1
#    #   print(s)
#   else:
     
     
#      while s!=i:
#          s=s+1
#          print(s)
        
        
     
# list=[]
# row=3
# col=4
# s=0
# for i in range(row):
#   ram=[]
#   for j in range(col):
#     ram.append(s)
#     s=s+1
#   s=0
#   list.append(ram)
# print(list)



# list=[]
# row=3
# col=4
# z=0
# for i in range(row):
#   ram=[]
#   for j in range(col):
#     ram.append(z)
#     z=i+z
#   z=0
#   list.append(ram)
# print(list)
  
  
  
  
  
# #write a python program to sum of list
# ram=[2,3,45,66,75,7,4,63]
# s=0
# for i in ram:
#   s=s+i
# print(s)



# # #write a program to push all the zero end the list
# list3=[10,0,12,9,0,15,19,0]
# list1=[]
# print("The old list is = ",list3)
# for i in list3:
#   if(i==0):
#     list1.append(i)
#     list3.remove(i)
# print("All zero at the end of the list = ",list3+list1)


# #write a program to  put first number at the end of list
# list=[12,33,543,53,2,4]
# list1=[]
# print("The list in old form = ",list)
# for i in list:
#     list1.append(i)
#     list.remove(i)
#     break
# print("first element trancfer at the end of list = ",list+list1)




# # find the majority function in the list
# list=[10,12,9,0,15,19,0]
# list.sort()
# count=0
# s=0
# print(list)
# for  i in list:
#     if(i==s)
    
    
# # # find the number is divisible by 7 ,but not multiply by 5,between
# #2000 and 3200(both include)
# num=2000
# num1=7
# num2=5
# count=0
# list=[]
# for i in range(num,3200):
#     if(i%num1==0 and i%num2!=0):
#         list.append(i)
        
# print(list)




# ## write a python program to append a list into another list
# list=[24,32,543,53,54,3]
# list1=[345,464,644,64,32,54]
# for i in list1:
#     list.append(i)
# print(list)

### write a program to find a second smaller number
# list=[34,52,42,42,1,1,34,0,56,6]
# list.sort()
# # print(list)
# print(list[1])


## write a program to check a list contain a sublist
# a=[2,4,3,5,7]
# b=[9,10,7]
# c=[3,7]
# for i in a:
#     for j in b: 
#         if(i==j):
#             print("yes b is in a")
#             break
#         # else:
#         #     print("no")
    
#     for k in c:
#         if(k==i):
#             print("yes c is in a")
#         # else:
#         #     print("No")
#         break
        
        
# ## convert a multiple intiger into single intiger
# list1=[12,43,45,66,65]
# s=""
# for i in list1:
#     s=s+str(i)
# s=int(s)
# print(s)


# #write a program to generate group of five consecutive number in a list :-
# list=[]
# row=5
# col=5
# z=1
# # HMT=int(input("Enter the value of Hmt = "))
# for i in range(row):
#    list1=[]
#    for j in range(col):
#       list1.append(z)
#       z=z+1
#    list.append(list1)
# print(list)


# # write a program to generate group of five consecutive number in a list:-
# list=[12,3,45,6,7],[32,53,246,21]
# list1=[]
# for i in list:
#    # print(i)
#    list1.append(i)
# print(list1)




## write a python program to the last element in a list with another list:-





# ## write a program to to check number given in  list are divisible of 9 or not using online loop
# list=[10,18,63,81,20,45,89]
# for i in list:
#   if(i%9==0):
#      print(i)








# #write a program to write odd number using loop
# num=100
# for i in range(0,num+1):
#    if(i%2!=0):
#       print(i)
#    # else:
#    #    print(i )


# write a program  using function to return odd number using online loop
# ## write a function to return string have length greater then 5 ,using online loop
# list=[]
# HMT=int(input("Enter the name of studndt = "))
# for i in range(HMT):
#    Name=input("Enter the name of person = ")
#    if(len(Name)>4):
#     list.append(Name)
# print(list)



# # wap to using one line loop print series up to 100
# n=7
# for i in range(7,100):
#    print(n)
#    n=n+3
#    print(n)
#    n=n-2

# n=7
# for i in range(7,100):
#    print(n)
#    if(i%2==0):
#       n=n+3
#    else:
#       n=n-2

## write a python program to remove consecutive dublicate from a given list
# list=[0,0,1,2,3,4,4,5,6,6,6,7,8,9,4,4]
# s=0
# for i in list:
#    j=s+i
#    if(j==i):
#       if(j==i):
#          remove(i(j))


# # Python code to remove duplicate elements
# def Remove(duplicate):
# 	final_list = []
# 	for num in duplicate:
# 		if num not in final_list:
# 			final_list.append(num)
# 	return final_list
# # Driver Code
# duplicate = [2, 4, 10, 20, 5, 2, 20, 4]
# print(Remove(duplicate))



# ## write a python program to remove duplicate elements
# list=[1,2,3,1,1,3,45,2,2,4]
# list1=[]
# print("Old list with duplicate number = ",list)
# for i in list:
#    if(i not in list1 ):
#       list1.append(i)
# print(list1)


# ## find the largest number in the list
# li=[11,11,1,1,1,1,1,1,1,1,1,1,1,1,2,2,3,3,3,3,4,5,5,5,5,5,5,5]
# li.sort()
# j=0
# mai=[]
# # l=[]
# for i in range(len(li)):
#     l=[]
#     for j in range(len(li)):
        
#         if(li[i]==li[j]):
#             # print(li[i],end="")
#             l.append(li[i])
#             # break
#     mai.append(l)
# print(mai)
# n=[]
# for k in range(len(mai)):
#     if mai[k] not in n:
#         n.append(mai[k])


# m=[]
# for p in range(len(n)):
    
#     m.append(len(n[p]))
#     n[p].append(len(n[p]))
   
    
# print("working list:",n)
# maxx=max(m)
# print(maxx)  

# for mm in range(len(n)):
#     if n[mm][-1]==maxx:
#         print(n[mm][0],"this number is majority in the list")



##write  a program to print majority number in the list :-
list=[32,421,1,3,4,4,33,4,4,3,54,4,4]
count=0
temp=0
index=0
for x in range(0,len(list)):
   # print(list[x])
   temp=list.count(list[x])
   # print(temp)
   if(temp>count):
      count=temp
      index=x
      # print(count)
m=list[index]
print("The most frequent number of the list is : ",m)
print("THe number appeared : ",count,"time in list")