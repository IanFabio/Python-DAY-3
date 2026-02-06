import turtle as s
import colorsys as cs

s.speed(100)
s.setup(800,800)
s.tracer(10)
s.width(2)
s.bgcolor("black")

for j in range (25):
    for i in range (15):
        s.color(cs.hsv_to_rgb(i/15, j/25,1))
        s.right(90)
        s.circle(200-j*4,90)
        s.left(90)
        s.circle(200-j*4,90)
        s.right(100)
        s.circle(50,24)
s.hideturtle()
s.done()