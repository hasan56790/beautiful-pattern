import turtle

# Create turtle
t = turtle.Turtle()
t.speed(0)
screen = turtle.Screen()
screen.bgcolor("black")

# Simple color list
colors = ["red", "orange", "yellow", "lime", "cyan", "violet", "white"]

# Draw pattern
for i in range(200):
    t.color(colors[i % 7])  # Cycle through colors
    t.forward(i * 1.5)
    t.right(91)
    t.width(i/50 + 1)  # Gradually increase width

# Hide turtle and display
t.hideturtle()
turtle.done()