from pico2d import *
import math

open_canvas()

# 이미지 로드
grass = load_image('grass.png')
character = load_image('character.png')


def draw_background():
    """배경 그리기"""
    grass.draw(400, 30)


def draw_character(x, y):
    """캐릭터를 지정된 위치에 그리기"""
    clear_canvas()
    draw_background()
    character.draw(x, y)
    update_canvas()
    delay(0.02)


def move_rectangle():
    """사각형 운동 - 화면 테두리를 따라 이동"""
    print("사각형 운동 시작")

    # 하단에서 우측으로
    for x in range(50, 750, 5):
        draw_character(x, 90)

    # 우측에서 상단으로
    for y in range(90, 510, 5):
        draw_character(750, y)

    # 상단에서 좌측으로
    for x in range(750, 50, -5):
        draw_character(x, 510)

    # 좌측에서 하단으로
    for y in range(510, 90, -5):
        draw_character(50, y)


def move_circle():
    """원 운동 - 화면 중앙을 중심으로 원형 이동"""
    print("원 운동 시작")

    center_x = 400
    center_y = 300
    radius = 200

    for degree in range(0, 360, 3):
        x = center_x + radius * math.cos(math.radians(degree))
        y = center_y + radius * math.sin(math.radians(degree))
        draw_character(x, y)


def main():
    """메인 함수 - 사각형과 원 운동을 무한 반복"""
    running = True

    while running:
        # 사각형 운동 실행
        move_rectangle()

        # 원 운동 실행
        move_circle()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("프로그램이 중단되었습니다.")
    finally:
        close_canvas()
