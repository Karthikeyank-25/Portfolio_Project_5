# IMPORTING PACKAGES :
from turtle import Turtle, Screen
from bricks import Bricks
import time

# CREATING SCREEN :
screen = Screen()
screen.title("Break Down")
screen.setup(width=700, height=700)
screen.bgcolor("black")
screen.tracer(0)

# SCORECARD :
topic = Turtle()
topic.goto(0,300)
topic.hideturtle()
topic.color("white")
topic.write(arg="Score: 0",align="center",font=("Courier",24,"bold"))
topic.penup()

# CREATING PADDLE :
paddle = Turtle(shape="square")
paddle.goto(0,-270)
paddle.shapesize(stretch_wid=1, stretch_len=6)
paddle.color("white")
paddle.penup()

# CREATING BALL :
ball = Turtle(shape="circle")
ball.color("white")
ball.shapesize(stretch_wid=1, stretch_len=1)
ball.penup()
ball.goto(0,-200)

# FUNCTIONS :
# MOVING RIGHT :
def right():
    paddle.forward(25)
# MOVING LEFT :
def left():
    paddle.backward(25)
# MAKING BRICKS WALL :
def bricks_wall():
    all_bricks = []
    x_positions = [-270, -180, -90, 0, 90, 180, 270]
    y_positions = [280, 240, 200]
    for x in x_positions:
        for y in y_positions:
            brick = Bricks()
            if y == 280:
                brick.color("red")
            elif y == 240:
                brick.color("orange")
            else:
                brick.color("yellow")
            brick.goto(x,y)
            all_bricks.append(brick)
    return all_bricks

# LISTENING SCREEN ACTIONS :
screen.listen()
# REACTING FOR USING BUTTONS :
screen.onkey(right, "Right")
screen.onkey(left, "Left")

# REQUIREMENT VARIABLE :
score = 0
ball.x_move = 10
ball.y_move = 10

# CREATING BRICKS WALL :
bricks_list = bricks_wall()

# STARTING GAME :
game = True
while game :
    screen.update()
    # MOVING BALL :
    new_x = ball.xcor() + ball.x_move
    new_y = ball.ycor() + ball.y_move
    ball.goto(new_x, new_y)
    time.sleep(0.08)
    # REFLECTING FROM SIDE WALL :
    if ball.xcor() > 330 or ball.xcor() < -330 :
        ball.x_move *= -1
    # REFLECTING TOP WALL :
    if ball.ycor() > 280 :
        ball.y_move *= -1
    # REFLECTING WITH THE PADDLE :
    if ball.distance(paddle) < 50 and ball.ycor() < -250 :
        ball.y_move *= -1
    # MAKING BRICKS WALL :
    for brick in bricks_list:
        if ball.distance(brick) < 35:
            brick.hideturtle()
            bricks_list.remove(brick)
            score += 1
            topic.clear()
            topic.write(arg=f"Score: {score}",align="center",font=("Courier",24,"bold"))
            ball.y_move *= -1
            break
    # STOP THE GAME AFTER LOSING :
    if ball.ycor() < -300:
        paddle.hideturtle()
        ball.hideturtle()
        topic.clear()
        topic.goto(0, 0)
        topic.write(arg=f"   GAME OVER\nFinal Score: {score}", align="center", font=("Courier", 24, "bold"))
        game = False
    # REFILLING THE BRICKS :
    if len(bricks_list) == 0 :
        bricks_list = bricks_wall()

# CLOSING SCREEN :
screen.exitonclick()