## write a python program to find the odd number from the given list.
# ram=[23,3,4,5,5,432,3]
# syam=[2,34,34,5,4,5,5,34]
# l=[]
# for ram1 in ram:
#  if(ram1%2!=0):
#     l.append(ram1)
# print(l)

# ram1=list(filter(lambda x:x%2!=0,ram))
# print(ram1)




## write a python program to exracte upper latter from the mixed string.
# ram=["ram","syam","Radha","sita","radha","RAM","RAJA","SITA"]
# l=[]
# ram1=(filter(lambda a:a==a.capitalize(),ram))
# print(list(ram1))
# for i in ram:
#    if(i==i.upper()):
#       l.append(i)
# print(l)




## Write a a python function that filter  out all that element  less then or equal to specific value from a list number using the filter function.
# ram=[23,234,3,434,543,543,34,34,34,]
# ram1=list(filter(lambda x:x<=434,ram))
# print(ram1)



## Write a python function the filter out the vowel in the list.
# list2=["a","b","c","i","o","u","j","k","a","b","w","e","p","o"]
# s=["a","i","o","u","e"]
# k=[]
# for i in list2:
#    for j in s:
#       if(j==i):
#          i=i
#          print(i)
#          k.append(i)
# print(k)

# list1=list(filter(lambda x,y:x.item==y.item,list2,s))
# print(list1)




# Write a python function to print the empty string in the list.
# ram=["rew"," ","ram","sita"," "," "]
# # count=0
# # for i in ram:
# #    if(i==" "):
# #       count=count+1
# # print(count)
# ram1=list(filter(lambda x:x==" ",ram))
# print(ram1)
# ram1=ram1.count()
# print(ram1)




##write a python program to find the prime number using filter function.
# ram=int(input("Enter the value of num1 = "))
# count=0
# for i in range(1,ram+1):
#    # print(i)
#    if(ram%i==0):
#     count=count+1
# if(count==2):
#    print(ram,"is prime number and divisible =",count)
# else:
#    print(ram,"is not prime number and divisible = ",count)