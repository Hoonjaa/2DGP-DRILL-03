from pico2d import *
import math

open_canvas()

boy = load_image('character.png')


def move_top():
    print('Moving top')
    for x in range(0, 800, 5):
        draw_boy(x, 550)


def move_right():
    print('Moving right')
    for y in range(550, 50, -5):
        draw_boy(800, y)


def move_bottom():
    print('Moving bottom')
    for x in range(800, 0, -5):
        draw_boy(x, 50)


def move_left():
    print('Moving left')
    for y in range(50, 550, 5):
        draw_boy(0, y)


def move_rectangle():
    print("move rectangle")
    move_top()
    move_right()
    move_bottom()
    move_left()


def move_circle():
    print("move circle")
    r = 200
    for deg in range(0, 360, 2):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_boy(x, y)


def move_triangle_side1():
    print('Moving triangle side 1 (bottom)')
    # 하단 수평선: 왼쪽에서 오른쪽으로
    for x in range(200, 600, 5):
        draw_boy(x, 100)


def move_triangle_side2():
    print('Moving triangle side 2 (right diagonal)')
    # 우측 상향 대각선: 우하단에서 상단으로
    for i in range(0, 80, 1):
        x = 600 - i * 2.5  # x는 600에서 400으로 감소
        y = 100 + i * 5    # y는 100에서 500으로 증가
        draw_boy(x, y)


def move_triangle_side3():
    print('Moving triangle side 3 (left diagonal)')
    # 좌측 하향 대각선: 상단에서 좌하단으로
    for i in range(0, 80, 1):
        x = 400 - i * 2.5  # x는 400에서 200으로 감소
        y = 500 - i * 5    # y는 500에서 100으로 감소
        draw_boy(x, y)


def move_triangle():
    print("move triangle")
    move_triangle_side1()
    move_triangle_side2()
    move_triangle_side3()


def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.01)


while True:
    move_rectangle()  # 사각 운동 먼저 실행
    move_circle()     # 이어서 원운동 실행
    move_triangle()   # 이어서 삼각형 운동 실행
    break


close_canvas()
