from turtle import Turtle, Screen
starting_positions = [(0, 0), (-20, 0), (-40, 0)]
move_distance = 20

up = 90
down = 270
left = 180
right = 0

class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]
    
    def create_snake(self):
        for position in starting_positions:
            self.add_segment(position)
    
    def add_segment(self, position):
        new_segment = Turtle("square")
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(position)
        self.segments.append(new_segment)
    
    def extend(self):
        self.add_segment(self.segments[-1].position())
    
    def move(self):
        for segment_number in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[segment_number - 1].xcor()
            new_y = self.segments[segment_number - 1].ycor()
            self.segments[segment_number].goto(new_x, new_y)
        self.head.forward(move_distance)
    
    def up(self):
        if self.head.heading() != down:
            self.head.setheading(90)

    def down(self):
        if self.head.heading() != up:
            self.head.setheading(270)

    def left(self):
        if self.head.heading() != right:
            self.head.setheading(180)
        
    def right(self):
        if self.head.heading() != left:
            self.head.setheading(0)