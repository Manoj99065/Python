# # # write a python program those number is divide by 7 and multiply by 5 between 1500 to 2700
# for i in range(1500,2700+1):
#    if((i%7==0)and(i%5==0)):
#       print("THis number is multiply by 7 and divide by 5 = ",i)


#  write a python program to convert the given number into celsius to fahrenheit.
# c=45
# j=c/5
# print(j)
# k=j-32/9
# print(k)
# c=60
# f=(c*1.8)+32
# print(f)

# f=45
# k=(f-32)*5/9
# print(k)



# Import the 'random' module to generate random numbers
# import random

# # Generate a random number between 1 and 10 (inclusive) as the target number
# target_num, guess_num = random.randint(1, 10),0

# # Start a loop that continues until the guessed number matches the target number
# while target_num != guess_num:
#     # Prompt the user to input a number between 1 and 10 and convert it to an integer
#     guess_num = int(input('Guess a number between 1 and 10 until you get it right : '))

# # Print a message indicating successful guessing once the correct number is guessed
# print('Well guessed!') 



# import random
# M,t=random.randint(1,10),0
# while M!=t :
#    t=int(input("ENTER THE NUMBER = "))
# print("guess is successfully = ",M)



# write a  python program to construct the given formate
# for i in range(0,5):
#    print("*",end=" ")
#    for j in range(0,i):
#       print("*",end=" ")
#    print("")
# for I in range(0,4):
#       print("*",end=" ")
#       for J in range(3,I,-1):
#          print("*",end=" ")
#       print(" ")



## write a python program accept a word from the user and reverse it.
# ram= input("ENter the value of name = ")
# sita=ram[::-1]
# print(sita)


# for i in range(1,6):
#    if(i%3!=0):
#       print(i)



# write a python program to create fibonacci series in the python
# s=1
# r=0
# for i in range(1,10):
#    # t=s
#    print(r)
#    t=r
#    r=s+r
#    s=t



## write a python program to iterate a given list in which given number is divide by 3 is fibb and divided by 5 buzzf
# for i in range(0,51):
#    # print(i)
#    if(i %3==0):
#       print("fizz")
#    elif(i%5==0):
#       print("fibbuzz")
#    else:
#       print(i)



# for i in range(1500,2700+1):
#    if((i%7==0)and(i%5==0)):
#       print(i)


# fah=int(input("Enter the value of fahrenheit := "))
# c=(fah-32)*9/5
# print("The celsius is := ",c)



##
# cel=int(input("Enter the value  of celsius := "))
# fah=(cel*1.8)+32
# print("The fahrenheit is ",fah)


# for i in range(0,5):
#    print("*",end=" ")
#    for j in range(0,i):
#       print("*",end=" ")
#    print("")
# for I in range(4,0,-1):
#    print("*",end=" ")
#    for J in range(1,I):ṇ
#       print("*",end=" ")
#    print("")


# i=(input("Enter the string := "))
# j=i[::-1]
# print(j)
# if(j==i):
#    print("THis number is palidron = ",j)
# else:
#    print("THe giben nubmber is not palindron = ",i)

# r=1,24,5,3,643,75,234,567
# count1=0
# count=0
# for i in r:
#    if(i%2==0):
#       count1=count1+1
#    else:
#       count=count+1
# print("The number of even number = ",count1)
# print("The number of odd number = ",count)





# for i in range(0,7):
#    if(i==3):
#       continue
#    elif(i==6):
#       continue
#    # if((i==3)and(i==6)):
#    print(i)



# s=int(input("Enter the value of num = "))
# # s=0
# count=1
# for i in range(1,10):
#    print(s)
#    ram=s
#    s=s+count
#    count=ram




# s=[]
# ram=[]
# syam=[]
# ram1=[]
# for i in range(0,3+1):
#      ram.append(0)
# # print(ram)
# for j in range(0,3+1):
#    syam.append(j)
# for k in range(0,7,2):
#    ram1.append(k)
#    print(k)
# s.append(ram)
# s.append(syam)
# s.append(ram1)
# print(s)

# for  i in range(0,10,+2):
#    print(i)



# sita=[]
# ram=[0,1,2,3]

# syam=[]
# for i in ram:
#    s=i*0
#    syam.append(s)
# # print(syam)


# syam1=[]
# for j in ram:
#    S=j*1
#    syam1.append(S)
# # print(syam1)


# syam2=[]
# for K in ram:
#    K=K*2
#    # syam5=K*2
#    syam2.append(K)

# # print(syam2)


# sita.append(syam)
# sita.append(syam1)
# sita.append(syam2)
# print(sita)



# # ###
# ram="jai "
# count=0
# for i in ram:
#    if(i==" "):
#       count=count+1
# print("The total number of word in this sentence is :=", count+1)
# for i in range(len(ram)):
#    j=i+1
# print("The total number of word in this section is := ",j)




# pas=input("Enter password := ")
# paas="Manoj@123"
# if(pas==paas):
#    print("User password is successfully ")
# else:
#    print("Unvalied password ")


# for i in range(100,400+1):
#    # s=s
#    if(i%2==0):
#       s=(i,)
#       print(s,)



# for row in range(1,11):
#    # print(i,end=" ")
#    for col in range(1,11):
#       if(row>=4 and col<=1)  or  (row==1 and col>3 and col < 8) or( row >=4 and col==10) or(row==7 and col>1) or(row==2 and col ==2 )or (row==2 and col== 9):
#        print("*",end=" ")
#       else:
#        print(" ",end=" ")
#    print(" ")
      
      
      
# str1=input("Enter the alphabets := ")
# sr=["a","e","i","o","u"]
# # for i in sr:
# if(str1 in sr):
#       print("The given number is vowel := ",str1)
# else:
#       print("The given number is not vowel := ",str1)

# for row in range(0,10):
#       # print(row,end=" ")
#       for col in range(0,10):
#          if(row==0 and col<5) or (col==0 and row>0) or (col==9 and row==2 and row==2) or (row==1 and col==9) or (col==9 and row>=3 and row < 8) or(row==8 and col==9) or (col<5 and row==9):
#             print("*",end=" ")
#          else:
#             print(" ",end="")
#       print(" ")


# for i in range(0,5):
#    for j in range(0,6):
#       print("*",end=" ")
#    else:
#       print(j,end=" ")
#    print(" ")



# num1=int(input("Enter the value of dog age := "))
# if(num1<0):
#    exit()
# elif(num1<=2):
#    print ("THis number is positive := ")
# else:
#    num=21+(num1-2)*4
#    print("Enter the value of dog age is equal to human year :=",num )



# r=["january","february","march","april","april","june","july","august","september","october","november","december"]
# Month=input("Enter the name of input := ")
# Month=Month.lower()
# if("january" in r):
#    print(30 , 31)
# match Month:
#    case "january":
#       print("31 days in Month")
#    case "february":
#       print("29/28")
#    case"march":
#       print("31")
#    case"April":
#       print("30")
#    case"may":
#       print("31")
#    case"june":
#       print("30")
#    case"july":
#       print("31")
#    case"august":
#       print("31")
#    case"september":
#       print("30")
#    case"october":
#       print("31")
#    case"november":
#       print("30")
#    case"december":
#       print("31")


# # write a python program to find the sum of two number between 20 and 15
# l=[15,16,17,18,19,20]
# def fun(x,y):
#    pr=x+y
#    for i in range(15,21):

#       if(i in l):
#         print(pr,"This output will be present in this")
#       else:
#         print("not between this")
#       break
# a=10
# b=12
# fun(a,b)




## write a python program to check given number equilateral,isosceles and scalene.
# print("Enter the size of the triangle : ")
# num1=int(input("Enter the size of triangle base := "))
# num2=int(input("Enter the size triangle one left side := "))
# num3=int(input("Enter the size triangle another right side := "))
# if(num1==num2 and num2== num3):
#   print("This is a equilateral triangle ")
# elif(num1!= num2) and (num2!=num3):
#   print("THis is a scalene Triangle ")
# else:
#   print("THis is a equilateral triangle ")
  


## match the your age to chinese zodiac .
# Age=int(input("Enter the your age =  "))
# if(Age-2000)%12==0:
#   print("Dragon")
# elif(Age-2000)%12==1:
#   print("Snake")
# elif(Age-2000)%12==2:
#   print("Horse")
# elif(Age-2000)%12==3:
#   print("Goat")
# elif(Age-2000)%12==4:
#   print("Monkey")
# elif(Age-2000)%12==5:
#   print("Roster")
# elif(Age-2000)%12==6:
#   print("Dog")
# elif(Age- 2000)%12==7:
#   print("pig")
# elif(Age-2000)%12==8:
#   print("Rat")
# elif(Age-2000)%12==9:
#   print("Ox")
# elif(Age-2000)%12==10:
#   print("Tiger")
# # elif(Age==2011):
#   # print("")


# ## find the median of given number ?
# ram=[]
# sita=[]
# num1=input("Enter the input of num1 := ")
# ram.append(num1)
# # ram=int(ram)
# # for i in ram:
#   # i=int(i)
# i= [int(i) for i in ram [0].split(',')]
# # for i in ram:
# #  print(i)
# sita.append(i)
# # print(sita)
# R=sorted(i)
# print(R)
# r=(len(R))
# if(r%2!=0):
#   s=(r//2)
#   print(R[s])
# else:
#   S=r//2
#   t=(R[S]+R[S-1])
#   t=t//2
#   print(t)


# Year=int(input("Enter the year := "))
# Month=int(input("Enter the Month := "))
# if (Month<=12):
#   Months=Month
# Days=int(input("Enter the Days := "))
# if(Days<=12):
#   # Day1=Days
#   Day=Days+1
# print("[",Day,":",Months,":",Year,"]")



# # find the avarage of THis quatition ?
# ram=[]
# s=(input("Enter the value in ram := "))

# ram.append(s)
# # ram.remove(0)
# i=[int (i) for i in ram [0].split(',')]
# # print(i)
# i.remove(0)
# s=len(i)
# print(i)
# count=0
# for j in i:
#    count=count+j
# print( "The sum of this number",count)
# manoj=count/s
# print("THe avrage of this number is := ",manoj)



## write a python program to multiplication of given number.
# num=int(input("Enter the value of num := "))
# for i in range(0,11):
#    s=num*i
#    print(i,"*",num,"=",s)

# for i in range(0,10):
#    for j in range(0,i):
#       print(i,end=" ")
#    print(" ")
