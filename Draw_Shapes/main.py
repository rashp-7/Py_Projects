#Using Python Turtle, draw filled polygons from a triangle to a decagon with each side measuring 80 units, dynamically calculate the turning angle, and assign a unique randomly selected colour to each shape without repetition.
import random
from turtle import Turtle,Screen

already_picked_color=[]
def pick_color():
    color_list = [
        'red', 'blue', 'yellow', 'purple', 'orange',
        'green', 'cyan', 'magenta', 'pink', 'brown'
    ]
    picked_color=random.choice(color_list)
    while picked_color in already_picked_color:
        picked_color = random.choice(color_list)
    already_picked_color.append(picked_color)
    return picked_color

def draw_shapes():
    for side in range(3,11):
        angle = 360/side
        clr = pick_color()
        tim.fillcolor(clr)
        tim.begin_fill()
        for i in range(side):
            tim.color(clr)
            tim.forward(80)
            tim.right(angle)
        tim.end_fill()

if __name__=='__main__':
    tim = Turtle()
    tim.shape('turtle')
    draw_shapes()
    screen = Screen()
    screen.exitonclick()


