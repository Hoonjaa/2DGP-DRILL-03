from pico2d import *

open_canvas()

boy = load_image('character.png')
grass = load_image('grass.png')

def move_top():
    print('Moving top')
    for x in range(20, 780, 5):
        draw_boy_and_grass(x, 550)
    pass


def move_right():
    print('Moving right')
    for y in range(550, 50, -5):
        draw_boy_and_grass(780, y)
    pass


def move_bottom():
    print('Moving bottom')
    for x in range(780, 20, -5):
        draw_boy_and_grass(x, 50)
    pass


def move_left():
    print('Moving left')
    for y in range(50, 550, 5):
        draw_boy_and_grass(20, y)
    pass


def move_rectangle():
    print("move rectangle")
    move_top()
    move_right()
    move_bottom()
    move_left()
    pass


def move_circle():
    print("move circle")
    r = 200
    for deg in range(0, 360):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300

        draw_boy_and_grass(x, y)
    pass


def draw_boy_and_grass(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    grass.draw_now(400, 30)
    delay(0.05)


def move_side_a():
    print('Moving side a')
    for x in range(200, 600, 5):
        draw_boy_and_grass(x, 90)
    pass


def move_side_b():
    print('Moving side b')
    x = 600
    for y in range(90, 490, 5):
        draw_boy_and_grass(x, y)
        x -= 2.5
    pass


def move_side_c():
    print('Moving side c')
    x = 400
    for y in range(490, 90, -5):
        draw_boy_and_grass(x, y)
        x -= 2.5
    pass


def move_triangle():
    print("move triangle")
    move_side_a()
    move_side_b()
    move_side_c()
    pass


while True:
    # move_circle()
    # move_rectangle()
    move_triangle()
    break
    pass


close_canvas()
