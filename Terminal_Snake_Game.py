import random
import os
import time

# Terminal Snake Game - Nokia style
WIDTH = 30
HEIGHT = 15
START_LENGTH = 3
START_SPEED = 0.18

ANIMALS = [
    ("r", "Rabbit", 5),
    ("m", "Mouse", 2),
    ("b", "Bird", 3),
    ("f", "Fish", 4),
    ("d", "Deer", 8),
]


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def place_food(snake):
    while True:
        position = (random.randint(1, WIDTH - 2), random.randint(1, HEIGHT - 2))
        if position not in snake:
            animal = random.choice(ANIMALS)
            return position, animal


def draw_board(snake, food, animal, score):
    clear_screen()
    print("===== TERMINAL SNAKE =====")
    print("Score:", score, "| Animal:", animal[1], "| Points:", animal[2])
    print("Controls: W/A/S/D move | Q quit")
    print("+" + "-" * (WIDTH - 2) + "+")

    for y in range(HEIGHT):
        row = "|"
        for x in range(WIDTH):
            if x == 0 or x == WIDTH - 1:
                continue
            position = (x, y)
            if position == snake[0]:
                row += "@"
            elif position in snake[1:]:
                row += "o"
            elif position == food:
                row += animal[0]
            else:
                row += " "
        print(row + "|")

    print("+" + "-" * (WIDTH - 2) + "+")


def main():
    snake = [
        (WIDTH // 2, HEIGHT // 2),
        (WIDTH // 2 - 1, HEIGHT // 2),
        (WIDTH // 2 - 2, HEIGHT // 2),
    ]
    direction = (1, 0)
    score = 0
    food, animal = place_food(snake)

    print("Welcome to Terminal Snake!")
    print("Eat animals to grow and earn points.")
    print("Use W/A/S/D to move. Press Q to quit.")
    input("Press Enter to start...")

    while True:
        draw_board(snake, food, animal, score)

        # Enter one direction key per turn.
        move = input("Your move (W/A/S/D, Enter to continue): ").lower().strip()

        if move == "q":
            break
        elif move == "w" and direction != (0, 1):
            direction = (0, -1)
        elif move == "s" and direction != (0, -1):
            direction = (0, 1)
        elif move == "a" and direction != (1, 0):
            direction = (-1, 0)
        elif move == "d" and direction != (-1, 0):
            direction = (1, 0)

        head_x, head_y = snake[0]
        new_head = (head_x + direction[0], head_y + direction[1])

        # Hit the wall?
        if (
            new_head[0] <= 0 or new_head[0] >= WIDTH - 1
            or new_head[1] < 0 or new_head[1] >= HEIGHT
        ):
            break

        # Allow moving into the old tail position if the tail moves away.
        will_eat = new_head == food
        body_to_check = snake if will_eat else snake[:-1]
        if new_head in body_to_check:
            break

        snake.insert(0, new_head)

        if will_eat:
            score += animal[2]
            food, animal = place_food(snake)
            print("You ate a", animal[1], "and earned", animal[2], "points!")
            time.sleep(0.5)
        else:
            snake.pop()

    clear_screen()
    print("===== GAME OVER =====")
    print("Final score:", score)
    print("Snake length:", len(snake))
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
