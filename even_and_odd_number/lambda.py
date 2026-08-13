# def xyz(n):
#   return lambda a:a*n
# y=xyz(19)
# print(y(2))

# y=lambda a,b:a*b
# print(y(4,8))

# summarized lambda function
# x=lambda x,y,z:x+y+z
# print(x(23,343,4))



# # when you have one function then you can multiply many number
# def function(n):
#   #  print(n)
#    # print(a)
#    return lambda a:a*n
# m=function(3)
# print (m(11))



# # uses same function definition to make both function,in the same program
# def xyz(n):
#    return lambda m:m*n
# r=xyz(23)
# z=xyz(12)
# print(r(34))
# print(z(1))




## write a python program to create a lambda function that adds 15 to a 
## given number passed in as an argument,also create a lambda function the multiplies
## argument x with argument y and print the result.

# def ram(radha):
#   radha=radha*1
#   # print(ram)
#   return lambda j:j+radha
# # ram=15
# s=ram(15)
# m=ram(15)
# print(s(10))
# print(m(33))



# write a python program to create a function that take one argument ,and that
# # argument will be multiplies with an unknown given number:

# def xyz(ram):
#   return lambda m:m*ram
# s=xyz(15)
# print(s(2))
# print(s(3))
# print(s(4))
# print(s(5))



# # write a python program to sort a list of tuples using lambda.
# s=[("english",88),("science",90),("math",97),("social science",82)]
# for i in s:
#   i=list(i)
#   print(s[i])
#   # s=sorted(i)
#   # print(s)


## write a python program to filter a list of integer using lambda.
# li=[1,2,3,4,5,6,7,8,9,10]
# l=[]
# s=[]
# def xyz(*ram):
#   for i in ram:
#     # return
#    if(i%2==0):
#     return lambda m:m*ram
#   else:
#     return lambda k:k*ram
# l=xyz(1,2,3,4,5,6,7,8,9,10)
# s=xyz(1,2,3,4,5,6,7,8,9,10)
# print(l(1))
# print(s(1))




# #  write a python program to square and cube every number in a given list of integer using lambda.
# def xyz(ram):
#   return lambda m=ram*ram*


# write a python program to find if a given string starts with a given character using lambda:
# def xyz(ram):
#   if(ram[0]==str):
#    print("yes")
#   else:
#     print("no")
# x=2,"ram is my frieds"
# xyz(x)



# ##
# def ram(x):
#    y=lambda a:a+x
#    # print(y)
#    print(y)
   
   
# x=lambda a:a*10
# print(x(3))
# x=lambda a,b,c:a*b*c
# print(x(2,3,4))


## 
# y=lambda a,b:a*b
# print(y(2,4))

##function
# def ram(n):
#    return lambda a:a*n
# x=ram(3)
# z=ram(5)
# print(x(11))
# print(z(10))

# y=lambda a:a*1
# s=15+10
# print(y(s))
# s=38+10
# print(y(s))



## write a python program
# def ram(x):
#    return lambda y:x+15
# s=5*2
# r=ram(s)
# print(r(s))
# j=20+13
# t=ram(j)
# print(t(j))


## write a program a number will be multiply given number:
# def ram(x):
#    return lambda a:a*x
# s=ram(2)
# y=ram(3)
# z=ram(4)
# print("print the number is multiply number of 15*2 :=",s(15))
# print("print the number is multiply number of 15*3 :=",y(15))
# print("print the number is multiply number of 15*4 :=",z(15))

## solve the following program using lambda function
# s=[("english",33),("hindi",55),("math",67)]
# for i in range (s):
#    print(i)


## write a python program to sort a dictionary.
# l=[{"make":"nokia","model":"13","color":"red"},{"make":"sumsung","model":"10","color":"red"}]
# l.sort(key=lambda x:x["model"])
# print(l)


# ## filter function in python
# s=[1,2,3,4,5,6,7,8,9]
# def ram(x):
#    # if(x%2==0):
#    print(s)
# k=list(filter(lambda x:x%2==0,s))
# print(k)
# t=list(filter(lambda x:x%2!=0,s))
# print(t)


## square and cube of given number:
# def ram(x):
#    return x*x*x
#    return x*x
# r=[1,2,3,4,5,6,7,8,9,10]
# s=list(map(ram,r))
# print(s):


# def ram(i):
#    print(r)
# #    s=list(map(i**2))
# #    print(s)
# r=[1,2,3,4,6,8]
# r=list(map(lambda x:x**2,r))
# print(r)
# j=list(map(lambda x:x**3,r))
# print(j)
# k=list(map(lambda y:y**4,r))
# print(k)



# #  write a python program to create a lambda function that adds 15 to given number and uses ass agument to print output 25 ,48
# def ram(n):
#  return lambda y:y*n
# r=10+15
# r1=ram(r)
# print(r1(1))
# s=48
# r1=ram(s)
# print(r1(1))


## write a python program that take one argument , and that argument will be multiply with as unknown given number.
# def ram(n):
#    return lambda x:x*n
# s=ram(2)
# print(s(15))
# r=ram(3)
# print(r(15))
# t=ram(4)
# print(t(15))



# ## write a python program to sort a list  of tuple using lambda:
# s=[("English",23),("science",43),("math",29)]
# s.sort(key=lambda x:x[1])
# print(s)


## write a python program to filter a list of integers using lambda:
# ram=[1,2,3,4,5,6,7,8,9,10]
# # l=[("this is even number :=")]
# # for i in ram:
# #    if(i%2==0):
# #       l.append(i)
# #    if(i%2!=0):
# #       print(i)
# # print(l)
#       # print(s)
#    # if(i%2!=0):
#    #    print(i)
# ram1=list(filter(lambda y:y%2==0,ram))
# print(ram1)
# ram2=list(filter(lambda y:y%2!=0,ram))
# print(ram2)



# write a python program to square and cube of given number :
# def cube(d):
#   return d*d
# li=[1,2,4,5,6,7,8,9]
# t=[]
# z=[]
# # s=list(map(cube,li))
# # print(s)
# for i in li:
#    s=i**2
#    # print(s)
#    t.append(s)   
#    r=i**3
#    z.append(r)
# print(t)
# print(z)



## 
# li=[1,2,3,4,5,6,7,8,9]
# s=list(map(lambda x:x**2,li))
# print(s)
# r=list(map(lambda y:y**3,li))
# print(r)
# z=list(map(lambda k:k**4,li))
# print(z)


# # write a python  program a given program start with string
# s=[1,2,3,4,5,6,7]
# if(s[0]=="str"):
#    print("This program are start with string .")
# else:
#    print("This program are not start with string .")
# #  y=list(filter(lambda y:y[0]=="str",s)):
# # print("start with string")
# # z=list(filter(lambda y:y[0]!="str",s))
# # print("not string ")




## write a python program to execrt month,year,day?
# import datetime
# s=datetime.datetime.now()
# print(s)
# y=lambda x:x.year
# print(y(s))
# m=lambda y:y.month
# print(m(s))
# d=lambda z:z.day
# print(d(s))



# ## write a python program given string have a number or not:
# ram="askjrtjjgj33kjdg"
# sita="skadjgjkjaj"
# radha="askdjkjgjagsj345"
# krishna="skljdkjgka"
# om="rajdgklj345"
# s="1423567890"
# for i in ram:
#   for j in s:
#      if(j in i):
#         print("true",j)
# for m in sita:
#    for n in s:
#       if(n in m):
#         print("true",n)
# for l in radha:
#    for k in s:
#       if (k in l):
#          print("true",k)
      # else:
         # print("false",)
      # else:
      #    print("false",n)
        
        


   #   else:
   #      print("false",j)
   
   # if()
   #    print("yes")
   #    print("true")
   # else:
   #    print("false")
   


# def is_number(string):
#     return any(char.isdigit() for char in string)

# print(is_number("1234"))  # True
# print(is_number("abc34"))  # False


### write a python program to check given string are have string or not
# def ram (sita):
#    return any(char.isdigit() for char in sita)
# print(ram("hello23"))
# print(ram("sita"))




## write a python program to create fibonacci series.
# s=5
# t=10
# s=1
# count=0
# ram=[]
# for i in range(t):
#    # print(count)
#    ram.append(count)
#    count1=count
#    count=count+s
#    s=count1
#    count=count
# print(ram)
#    # print(count)
# s=2
# t=1
# count=0
# l=[]
# for i in range(2):
#    # print(count)
#    l.append(count)
#    count1=count
#    count=count+1
#    s=count1
#    count=count
# print(l)




# # find the program itersection between two arrays.
# ram=[1,2,3,4,5,6,7,8,9]
# sita=[1,2,3,5,6,9]
# s=list(filter(lambda x:x in ram,sita))
# print(s)



## write a python program to count the even and odd number in the array.
# ram=[1,2,4,5,6,7,8,12,14,15]
# count=0
# for i in ram:
#    if(i%2==0):
#       count=count+1
#       # print(i)
# print("The even number in the list is := ",count)
# count1=0
# for j in ram:
#    if(j%2!=0):
#     count1=count1+1
# print("The odd number in the list is := ",count1)
# sita=len(list(filter(lambda x:x%2==0,ram)))
# print(sita)


## write a python program to determine the list heaving a list heaving a length 6.
# man=["monday","tuesday","Thursday","friday","saturday","sunday"]
# # for i in man:
# #    if(len(i)==6):
# #       print(i)
# manoj=list(filter(lambda x: len(x)in man))



### write a python program to add to list using map function and lambda
# ram=[1,3,4]
# sita=[2,3,4]
# om=list(map(lambda x,y: x+y,ram,sita))
# print(om)



## write a python program in which list are divide by 15 and 19 .
# ram=[13,23,5,3,57,3,15,30,45,38,95]
# sita=list(filter(lambda x:x%15==0 or x%19==0,ram))
# print(sita)


## write a python program to check given number is palindromes or not.
# sita=["sita","ram","kalka","navan","madam","ram","krisna"]
# for i in sita:
#    j=i
#    s=i[::-1]
#    if(j==s):
#       print("This element are palindrome := ",i)
   # else:
   #    print("This element are not palindrome  := ",i)




## multiply each number of the list are multiply given number.
# list1=[18,394,39,53,95]
# # for i in list:
# #    i=i*2
# #    print(i)
# ram=list(map(lambda x: x*2,list1))
# print(ram)


# write a python program to find a number with given range where every number is divide by digit.
# list=[12,-4,55,-43,543,-23,45,65]
# count=0
# for i in list:
#    if(i<0):
#    #  print(i)
#     i=-i
#     count=count+i
# print("The negative number in the list is := ",-count)
# count1=0
# for i in list:
#  if(i>0):
#     count1=count1+i
# print("The postive number in the list is := ",count1)


## using lambda function in the list to find the greater the another number.
# list1=[23,43,4,-453,4,-434,-34,34,34,6,5,-34]
# ram=list(filter(lambda x: x>0 ,list1))
# print(sum(ram))
# sita=list(filter(lambda y: y<0,list1))
# print(sum(sita))

# find the list with greater and smaller size and compare into each other.
# ram=[[3,2],[34,34,54,2,5],[35,56,45,3]]
# l=[]
# for i in ram:
#    # print(i)
#    sita=(len(i))
#    l.append(sita)
# print(l)
# print(max(l))
# ram(i)==l
# print(ram(i))










