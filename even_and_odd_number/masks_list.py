#This program are uses to solve the (%)and presentag of mark list of non medical student




# In this section enter the number of student below and equal to 100
English=int(input("Gain number by student in subject english below 100 so can enter the number below hundred so number gain by student  = "))
if(English<=100 or English<33 ):

    print("The number of english of student =",English)
else:
    English=int(input("Try again number get  by student in subject english below 100 = "))

    
    
# In this section can enter the number of student
Hindi=int(input("Gain number in hindi by student  by student below 100  so  student gain number="))
if(Hindi<=100 or Hindi<33):
 print("The number of student in hindi =",Hindi)
else:
   Hindi=int(input("Try again number get by number in hindi "))


# In this section can enter the number of student in Math
Math=int(input("Gain the number in math by studentbelow and equal to hundred so number is gain by student in hindi = "))
if(Math<=100 or Math < 33):
   print("Gain number by student in math = ",Math)
else:
   Math=int(input("Gain number of student in match = "))


# In this section can input the number of student in physics
Physics=int(input("The number is gain by student in physics below 100 and equal to 100 number gai student = "))
if(Physics<=100 or Physics<33):
   print("Gain number by student in physics =", Physics)
else:
   Physics=int(input("Gain number in student in physics =  "))


# In this section can enter the number of student (<=100)
Chemistry=int(input("Gain number in chemistry by student is below to 100 and equal to 100 so number gain student =  "))
if(Chemistry<=100 or Chemistry<33):
   print("Gain number in chemistry is by student =",Chemistry)
else:
   Chemistry=int(input("Gain  number by student in chemistry = "))
# Chemistry=chemistry






# if Number is below 33 any subject student can fail and print only one which subject user  can fail

if(English<33):
  print("Student are fail in English = ",English)
elif(Math<33):
   print("Student are fail in Math = ",Math)
elif(Hindi<33):
   print("Student are fail in Hindi = ",Hindi)
elif(Physics<33):
   print("Student are fail in physics  = ",Physics)
elif(Chemistry<33):
   print("Student are fail in chemistry  = ",Chemistry)
else:
   
   
   ## in this section solve to presentage of the total number if student are pass
 total=((English+Hindi+Math+Physics+Chemistry)/5)
print( "student gain precntage in this year" ,total)
if(total<=100 and total>80 ):
  print("Student Gain == Excellent grade = (A+) ")
elif(total<=79 and total>70):
   print("Student gain  == very very good  grade = (A)")
elif(total<69 and total>60):
   print("Student gain  == good grade (B)")
elif(total>33 and total<59):
   print("Try to Hard work and grade = (c) ")
else:
  print("you ara fail in this year")


