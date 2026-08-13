# python=" Basically python is an object oriented programming , which developed by  guido van rossum at cwi in netherlend."
# print('hello')
# print(5*3)
# '''data type in python :-
#    1. intiger,float,boolean,string,list,tuple,dictionary,set
#    2. intiger is an numberic value it can be positive and negative.
#    3. float is uses to store decimal value.
#    4. string is an collection of charcter is called is string.
#    5. list is an data type which is uses to store different type of value ,it can have indexing and mutable,dublicate value can have dictionary.
#    6. tuple is data type which is usese to store diffferent type of value ,it can have indexing but can not change value.
#    7. set is data type which is uses tho stroe diffrent type of value ,but is can not have dublicat value and it does not allow indexing.
#    8. dictionary is a data type which is uses to store differnet type of value it can store value in form of key ,and value .
#    '''


# ## swapping of given number.
# # a=3
# # b=45
# # b,a=a,b
# # print(a,b)


# # a=10
# # b=20
# # a=a-b
# # print(a)

# # b=a+b
# # print(b)
# # a=b-a
# # print(a,b)
# # print(a)



# # String value..
# str="aram is making life of any people jund."
# print(str)


# # Strings indexing and splitting.
# # ram="hello"
# # print(ram[-1])



# ## String indexing and splitting..
# ram="hello"
# print(ram[0:])



# ## capitalize()
# var="python is best language in another"
# print(var.capitalize())


# var="python is object oriented language "
# print(var.upper())


# v12="pytHONE IS THOSE LANGUAGE WHICH CAN HELP FOR DEVELOPE OF ARTIFICIAL INTELLIGENT"
# print(v12.title())



# # count(str[,beg,[end]])
# # count function in python
# ram="this is my best friend "
# s="i"
# print(ram.count(s))



# ram="this is my best friend "
# print(ram.islower())



# ram1="SITA IS MY BEST FRIEND  = "
# print(ram1.replace("IS",'was'))






# # multilevel inheritance
# class ram:
#    def ram1(sita):
#       print("ram said to sita ara you my real wife ")
# class ram1:
#    def ram2(sita1):
#       print("sita said yas my priytem i am real your wife ")
# class ram10(ram ,ram1):
#       def sita3(sita6):
#          print("oky")
# r=ram10()
# # r.ram1()
# # r.sita3()
# # r.ram2()
# print(issubclass(ram1,ram))




# class calculation_0:
#    def sum(self,c,b):
#       return c+b
# class calculation_1:
#       def mul(self,a,f):
#          return a*f
# class derived(calculation_0,calculation_1):
#       def divide(self,a,b):
#          return a/b
# d=derived()
# print(isinstance(d,derived))





class Employee:
   __count =0
   def __init__(self):
      Employee.__count=Employee.__count+1
   def display(self):
      print("the number of employee ",Employee.__count)
emp=Employee()
emp2=Employee()
try:
   print("error")
finally:
   emp.display()