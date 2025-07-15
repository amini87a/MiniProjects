import turtle
import random
import time
score=0
high_score=0
screen=turtle.Screen()
screen.title("Snake game")
screen.bgcolor("green")
screen.setup(width=600,height=600)
screen.tracer(0)

segments=[]
pen=turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.penup()
pen.hideturtle()
pen.goto(0,260)
pen.color("white")
pen.write("Score : 0 High score : 0",align="center",font=("cuorier",24 , "normal"))


head=turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("black")
head.penup()
head.goto(0,0)

food=turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0,100)

head.direction="stop"

def go_up():
    if head.direction!="down":
        head.direction="up"
def go_down():
    if head.direction!="up":
        head.direction="down"
def go_right():
    if head.direction!="left":
        head.direction="right"
def go_left():
    if head.direction!="right":
        head.direction="left"
def move():
    if head.direction=="up":
        head.sety(head.ycor()+20)
    if head.direction=="down":
        head.sety(head.ycor()-20)
    if head.direction=="right":
        head.setx(head.xcor()+20)
    if head.direction=="left":
        head.setx(head.xcor()-20)
screen.listen()
screen.onkeypress(go_up,"Up")
screen.onkeypress(go_down,"Down")
screen.onkeypress(go_right,"Right")
screen.onkeypress(go_left,"Left")

while True:
    screen.update()
    if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290:
        time.sleep(1)
        head.direction="stop"
        head.goto(0,0)
        for seg in segments:
            seg.goto(1000,1000)
        segments.clear()
        score=0
        pen.clear()
        pen.write(f"Score {score} : High score : {high_score}",align="center",font=("cuorier",24 , "normal"))

    if head.distance(food)<20:
        food.goto(random.randint(-290,290),random.randint(-290,290))
        new_seg=turtle.Turtle()
        new_seg.color("grey")
        new_seg.shape("square")
        segments.append(new_seg)
        new_seg.penup()
        score+=10
        if score>high_score:
            
            high_score=score
        pen.clear()
        pen.write(f"Score {score} : High score : {high_score}",align="center",font=("cuorier",24 , "normal"))
        
    for index in range(len(segments)-1,0,-1):
        x=segments[index-1].xcor()
        y=segments[index-1].ycor()
        segments[index].goto(x,y)
    if len(segments)>=1:
        x=head.xcor()
        y=head.ycor()
        segments[0].goto(x,y)
    time.sleep(0.1)
    move()
    for seg in segments:
        if seg.distance(head)<20:
            time.sleep(1)
            head.direction="stop"
            head.goto(0,0)
            for seg in segments:
                seg.goto(1000,1000)
            segments.clear()
            
screen.mainloop()

