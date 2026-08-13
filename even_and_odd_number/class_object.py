# class Myclass:
#    x=8
# p1=Myclass()
# print(p1.x)


## uses the __ init __ function in python
# class man:
#    def __init__(self,name,age):
#       self.name=name
#       self.age=age
# p1 = man("manoj",23)
# print(p1)



# class Person:
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age

# p1 = Person("John", 36)

# print(p1.name,p1.age)





# # uses of __ str__ function
# class person:
#    def __init__(self,name,age):
#       self.name=name
#       self.age=age
#    def __str__(self):
#     return f"{self.name}({self.age})"
# p1=person("manoj",34)
# print(p1)






## object method in python
# class manoj:
#    def __init__(self,name,age):
#       self.name=name
#       self.age=age
#    def function(self):
#       print("ram ram jai siya ram "+self.name,self.age)
# p1=manoj("hello",345)
# p1.function()



# ## inside of self parameter uses the object method
# class ram:
#    def __init__(myself,name,age):
#       myself.name=name
#       myself.age=age
#    def ram1(abc):
#       print("hello my name is "+abc.name)
# p=ram("manoj",34)
# p.ram1()




# modify  properties
# class ram:
#    def __init__(raja,name,age):
#       raja.name=name
#       raja.age=age
#    def ram1(raja):
#       print("hello ram ram share bhaiyo noo "+raja.name)
# p=ram("manoj",43)
# p.age=40
# print(p.age)


# class Person:
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age

#   def myfunc(self):
#     print("Hello my name is " + self.name)

# p1 = Person("John", 36)

# p1.age = 40

# print(p1.age)






# ## delete function in python
# class hello:
#    def __init__(self,name,age):
#       self.name=name
#       self.age=age
#    def function(self):
#       print("hello my name is "+self.name)
# p=hello("ramj",34)
# del p.age
# print(p.age)


# ## delete a particuler object in the python
# class ram:
#    def __init__(self,name,age):
#       self.name=name
#       self.age=age
#    def ram(abc):
#       print("my prboo name is ramm siya ram bolo jai jai ram "+abc.name)
# p=ram("manoj",234)
# del p
# print(p)



# # pass statment in python class
# class ram:
#    pass



# ## creating a class in python
# class ram:
#    # def ram1(self):
#    def __init__(self,name ,age):
#       self.name=name
#       self.age=age
#    def ram1(self):
#       print("may name and age is = "+self.name, "and roll_no is , "+self.age)
# c=ram("manoj","23")
# c.ram1()


# # count the number of object in the class
# class ram:
#    count=0
#    def __init__(self):
#       ram.count=ram.count+1
# s=ram()
# s1=ram()
# s2=ram()
# print("the nubmer of student in : ",ram.count)



## write a python program to create a class in python
# class ram:
#    x=4
# y=ram()
# print(y.x)



# ## uses  the init function
# class manoj:
#    def __init__(self,name ,age,class1):
#       self.name=name
#       self.age=age
#       self.class1=class1
# r=manoj("manoj ,",20," ,  5th sem polytechnic computer engineer")
# print(r.name,r.age,r.class1)



## creating an instance of the class
# class ram:
#   id="334"
#   roll_no="34"
#   def ram1(self):
#      print("my employee id"+self.id," \n and roll_no is"+self.roll_no)
# s=ram()
# s.ram1()

# ##  constructor .py
# class sita:
#    def __init__(self,name,age):
#       self.name=name
#       self.age=age
#    def ram(self):
#       print("my name is := "+self.name,"\n my age := "+self.age)
# s=sita("manoj","20")
# r=sita("swati","20")
# s.ram()
# r.ram()




## pass function
# class ram:
#    pass



# ## write a python program to print a element non-parameterized constructor
# class student:
#    def __init__(self):
#       print("This is non parametrized constructor = ")
#    def show(self,name):
#       print("hello",name)
# studen=student()
# studen.show(54)




# x=lambda a,b,c:a*b+cṇ
# print(x(23,42,2))


# def ram(n):
#    return lambda a:a*n
# syam=ram(22)
# radah=ram(12
# print(syam(11))
# print(radah(12))



# write a python program to create a class in which count the area of circle
# class ram:
#    def __init__(self,area):
#       area=3.14*area**2
#       self.area=area
#    def ra(self):
#       print("The area of the circle is = " ,+self.area)
# sita=ram(4)
# sita.ra()


## write a python class to print age of person
 
# class person:
#    def __init__(self,name,age,country):
#       self.age=age
#       self.name=name
#       self.country=country
#    def ram(sita):
#       print("Person age is : = ",+sita.age)
# syam=person("manoj",44,"india")
# syam.ram()






## write a python program to create calculator within the class
# class calculator:
#    def __init__(self,a,b):
#       self.a=a
#       self.b=b
#    def ram(sita):
#       print(sita.a+sita.b)
      
#    def ram1 (sita1):
#       print(sita1.a-sita1.b)
#    def ram2 (sita2):
#       print(sita2.a*sita2.b)
#    def ram3(sita3):
#       if(sita3.b!=0):
#        print(sita3.a/sita3.b)
#       else:
#          print("it is not divided by zero")
#    def ram4 (sita4):
#       print(sita4.a%sita4.b)
# d=calculator(34,45)
# r=int(input("Enter the vlaue a  = "))
# t=int(input("Enter the vlaue b  = "))
# s=calculator(r,t)
# d.ram()
# d.ram1()
# d.ram2()
# s.ram3()
# s.ram4()




# Write a python program to create a class which include class name cart. And include add and remove the item and calculate the total prize.
# class shopping:
#    def __init__(self,cart,prize,total,remove,):
#       self.cart=cart
#       self.prize=prize
#       self.total=total
#       self.remove=remove
#    def ram(self):
#       print("the total number of cart is "+self.cart,+self.prize, +self.total,+self.remove)
# t=shopping("item" ,1 ,        2,    3)
# s=shopping("cart ",445 ,     34    ,10)
# r=shopping("pan " ,34  ,     56    ,35 )
# t.ram()
# r.ram()
# # s.item=2
# s.ram()





## write a python program to that repersent a shape.
#  find the area of circle,tringle and squre
 
# class area:
#    def __init__(self,circle,perimeter,ram1):
#       # self.circle=circle
#       circle=3.14*circle**2
#       self.circle=circle
#       perimeter=perimeter*(22/7)*2
#       self.perimeter=perimeter
      
#       ram1=(circle*perimeter)/2
#       self.ram1=ram1
      
      
#    def ram (sita):
#       print(sita.ram1)
#       print("area of circle := ",+sita.circle)
#       print("perimeter of circle := ",+sita.perimeter)
# s=area(22,45,3)
# s.ram()




# ## write a python program to  create program to area of triangle 
# class triangle:
#    def __init__(self,len,hig):
#       len=(len*hig)/2
#       self.len=len
#       # hig=len+hig
#       # self.hig=hig
#    def ram(sita):
#       print("the area of the triangle is := ",sita.len)
#       # print(sita.hig)
# x=int(input("Enter the value len := "))
# y=int(input("Enter the value hight := "))
# s=triangle(x,y)
# s.ram()


## write a python program to create a program of perimeter of triangle
# class perimeter:
#    def __init__(self,b,h,w):
#       b=h+b+w
#       self.b=b
#    def ram (sita):
#       print("The perimeter of the triangle :=",sita.b)
# len=int(input("Enter the value of len"))
# width=int(input("Enter the value of karn"))
# higth=int(input("Enter the value of base"))
# s=perimeter(len,width,higth)
# s.ram()



# class ram:
#    def __init__(self,ram,syam):
#       self.ram=ram
#       self.syam=syam
#    def raja(self):
#       print(self.ram+self.syam)
# s=ram(12,32)
# s.raja()



# class employee:
#    id=10
#    name="syam"
#    def ram(self):
#       print(self.id,self.name)
# emp=employee()
# emp.ram()





## example
# class employee:
#    id =1
#    name="ravi"
#    def display(self):
#       print(self.id,self.name)
# emp=employee()
# emp.display()





## creating constructor in the class.
# class employee:
#    def __init__(self,id,name):
#       self.id=id
#       self.name=name
#    def ram(sita):
#       print(sita.id,sita.name)
# emp1=employee(123,"w4qw")
# emp1.ram()



# ## count the number of object of the class.
# class student:
#    count=0
#    def __init__(self):
#       student.count=student.count+1
# s1=student()
# s2=student()
# s3=student()
# print(student.count)



## non parameterized constructor.
# class student:
#    def __init__(self):
#       print("This is non parametrized constructor")
#    def show(self,name):
#       print("hello", name)
# stu=student()
# stu.show("ravi")


















