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
# count=0
# for i in ram:
#    if(i==" "):
#       count=count+1
# print(count)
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



##write a python programme to find out the even number from the list.
# ram=[3,345,2,3,4,5,6,78]
# ram1=list(filter(lambda x:x%2==0,ram))
# print(ram1)
# def ram(num):
#    def ram1(sita):
#       return sita%2==0
#    even=list(filter(ram1,num))
#    return even
# num=[3,23,3,4,3,2,43,43,78,4,4]
# print(ram(num))
# def ram(num):
#  def ram1(sita):
#       return sita%2==0
#  od=list(filter(ram1,num))
#  return od
# num=[34,34,34,345,543,5434,2,1]
# print(ram(num))



# write a python function to find the upper case string for the mixed string.
# ram=["ram","ita","adha","Manoj","Isha","ajputana","mahrana"]
# # ram1=list(filter(lambda x:x==x.capitalize(),ram))
# # print(ram1)
# def ram1(radha1):
#  def ram(sita):
#    return sita==sita.capitalize()
#  ram1=list(filter(ram,radha1))
#  return ram1
# radha=["ram","Manoj","Isha",]
# print(ram1(radha))



## Write a python function to find out the given list is greater then or lesser then given number.
# ram=[123,34,34,54,543,234]
# # manoj=list(filter(lambda x:x>=100,ram))
# # print(manoj)
# def ram(num):
#    def sita(radha):
#       return radha>=100
#    ram2=list(filter(sita,num))
#    return ram2
# syam=[23,2,1,2,3,4,5345,34,2345,3543,634,345]
# print(ram(syam))
##


## write a python function to create a list name and uses the extract stirng start with given vowel.
# ram=["ram","Radha","ramna","isha","manoj","english","apple","opper","Manoj","Isha","raJTA","TATA"]
# ram1=["a","A","e","E","i","I","o","O","u","U","v","V","M"]
# k=[]
# for i in ram:
#    i=i
#    # for j in ram1:
#    #  j=j
#    if(i[0] in  ram1):
#     k.append(i)
# print(k)
# def ram(pkl):
#      s=pkl[0].lower in ("o","e","a","v","w")
#      print(s)
# ram1=["sita","pooja","eveena","apple","operator"]
# ram(ram1)


# name=["ram","apple","banana","orange","sita","ludiyana","isha"]
# def ram(sita):
#    return sita[0] in ["a","e","i","o","u"]
# list1=list(filter(ram,name))
# print(list1)



## write a python function find the empty  string form the list of string using the filter function.
# ram=["sita"," ","radha","raman" list  is ",count)," "," "]
# ram1=[]
# ram2=list(filter (lambda x:x==" ",ram))
# # print(ram2)
# # ram1.append(ram2)
# # print(ram1)
# count=0
# for i in ram2:
#    if(i==" "):
#     count=count+1
# print("The empty string within the

# ram=["ram","sita"," "," ","ramayen","raven"," "]
# count=0
# def ram1(sita):
#    return sita==" "
# ram2=list(filter(ram1,ram))
# print(ram2)
# for i in ram:
#    if(i==" "):
#       count=count+1
# print(count,"string within the list is empty")

## write a python program find the prime number using filter.
# ram=23
# for i in range(1,ram+1):
#  i=i
# list1=list(filter(lambda x,y: x%y==0,ram,i))
# if(list1==2):
#     print("prime")
# else:
    # print("not prime")



##  write a python function  filter the list which containe some 5 word in the list.
# ram=["sita","manoj","isha","rajput","mrana","kambna"]
# def ram1(sita):
#     return len(sita)>=5
# # print(len(ram))
# raja=list(filter(ram1,ram))
# print(raja)




## write a python function inn python in which string can containe sub substring match which is specific given number.
# ram=["rm","sita","radha","rana","rajputana","kstriyea","b"]
# # list1=list(filter(lambda x:x is "a",ram))
# # print(list1)
# for i in ram:
#     if("y"in i):
#         print(i)

# ram1=["ert","ert","iorti","werit","eurito0"]
# def ram(sita):
#     for i in sita:
#         if("e" in sita):
#             return ram
# radha=list(filter(ram,ram1))
# print(radha)





# ## Write a python function find the 2 citity which popullation greater then 2 million.
# citites=[
#     ("ram",3),
#     ("sita",23456),
#     ("manoj",3456788765),
#     ("rajputana",3456789),
#     ("kripa",34567654),
# ]
# def ram(sita):
#     # for i in sita:
#     #     i=list(i)
#     #     i.values>=2000000
#         return sita[1]>200000000
# among=list(filter(ram,citites))
# print(among)




