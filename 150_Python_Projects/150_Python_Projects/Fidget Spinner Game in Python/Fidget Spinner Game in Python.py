from turtle import *

# Define the state dictionary with initial values
animation_state = {'rotation': 0}

def draw_spinner():
    """Draws the spinner with different colors and updates its rotation."""
    clear()
    rotation_angle = animation_state['rotation'] / 10
    right(rotation_angle)
    forward(100)
    dot(120, 'yellow')
    back(100)
    right(120)
    forward(100)
    dot(120, 'pink')
    back(100)
    right(120)
    forward(100)
    dot(120, 'purple')
    back(100)
    right(120)
    update()

def update_animation():
    """Updates the spinner's rotation and re-draws it."""
    if animation_state['rotation'] > 0:
        animation_state['rotation'] -= 1

    draw_spinner()
    ontimer(update_animation, 20)

def trigger_rotation():
    """Increases the rotation value to animate the spinner."""
    animation_state['rotation'] += 10

# Set up the Turtle graphics environment
setup(420, 420, 370, 0)
hideturtle()
tracer(False)
width(20)

# Bind the space key to the trigger_rotation function
onkey(trigger_rotation, 'space')
listen()

# Start the animation loop
update_animation()
done()
