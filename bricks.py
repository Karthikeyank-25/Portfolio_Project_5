# IMPORTING PACKAGES :
from turtle import Turtle
# CREATING CLASS BY INHERITING TURTLE PACKAGE :
class Bricks(Turtle) :
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=1, stretch_len=4)
        self.penup()