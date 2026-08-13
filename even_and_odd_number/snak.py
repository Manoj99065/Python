import turtle
import random
import time

delay=0.1
score=0
heighestscore=0


# snakbodies
bodies=[]

# Getting a screen \ canvas
s=turtle.Screen()
s.title("snake game")
s.bgcolor("gray")
s.setup(width=600,height=600)



#creating Snake head
head=turtle.Turtle()
head.speed(0)
head.shape("square")
head.fillcolor("blue")
head.penup()
head.goto(0,0)
head.dictionary="stop"


#snake food
food=turtle.Turtle()
food.speed(0)
food.shape("square")
food.color("yellow")
food.fillcolor("green")
food.penup()
food.ht()
food.goto(0,200)
food.st()


#score board
sb=turtle.Turtle9
sb.shape("square")
sb.fillcolor("black")
sb.penup()
sb.ht()
sb.goto(-250,-250)
sb.write("score:0  \  Highest Score: 0")


def moveup():
   if head.direction!="down":
      head.direction="up"
def movedown():
   if head.direction!="up":
      head.direction="down"
def moveright():
   if head.direction!="right":
      head.direction="left"
def moveleft():
   if head.direction!="left":
      head.direction="right"
def movestop():
   head.direction="stop"
def move():
   if head.direction=="up":
      y=head.ycor()
      head.sety(y+20)
   if head.direction=="down":
      y=head.ycor()
      head.sety(y-20)
   if head.direction=="left":
      x=head.ycor()
      head.sety(x-20)
   if head.direction=="right":
      x=head.ycor()
      head.sety(x+20)
      
      
      
#event Handling - key mapping.
      if head.distance(food)<20:
         # move the food to new random palce
         x=random.randint(-290,290)
         y=random.randint(-290,290)
         food.goto(x,y)
         
         #increase the length of snake
         body=turtle.Turtle()
         body.speed(0)
         body.penup()
         body.shape("square")
         body.color("red")
         
         body.fillcolor("black")
         bodies.append(body)
         
         #increase the score
         score+=10
         
         #change delay
         delay-=0.001
         
         #update the heighest score
         if score>highestscore:
            highestscore=score
         sb.clear()
         sb.write("score: () Heighest score")
         
         
         