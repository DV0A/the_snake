from random import randint

import pygame as pg
# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Цвет границы ячейки
BORDER_COLOR = (93, 216, 228)

# Цвет яблока
APPLE_COLOR = (255, 0, 0)

# Цвет змейки
SNAKE_COLOR = (0, 255, 0)

# Скорость движения змейки:
SPEED = 20

# Настройка игрового окна:
screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pg.display.set_caption('Змейка')

# Настройка времени:
clock = pg.time.Clock()


class GameObject:
    """Базовый класс для наследования."""

    def __init__(self, body_color=None):
        """Инициализирует игровой объект."""
        self.position = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.body_color = body_color

    def draw(self):
        """Отрисовывает объект на поверхности."""


class Apple(GameObject):
    """Класс яблока."""

    def __init__(self, snake_position=None):
        """Инициализирует яблоко со случайной позицией."""
        super().__init__(APPLE_COLOR)
        x = randint(0, GRID_WIDTH - 1) * GRID_SIZE
        y = randint(0, GRID_HEIGHT - 1) * GRID_SIZE
        self.position = (x, y)
        self.randomize_position(snake_position)

    def draw(self, surface):
        """Отрисовывает яблоко на поверхности."""
        rect = pg.Rect(
            self.position,
            (GRID_SIZE, GRID_SIZE)
        )
        pg.draw.rect(surface, self.body_color, rect)
        pg.draw.rect(surface, BORDER_COLOR, rect, 1)

    def randomize_position(self, snake_position):
        """Устанавливает случайную позицию для яблока."""
        x = randint(0, GRID_WIDTH - 1) * GRID_SIZE
        y = randint(0, GRID_HEIGHT - 1) * GRID_SIZE
        random_apple = (x, y)
        if random_apple in snake_position:
            self.randomize_position(snake_position)
        else:
            self.position = random_apple


class Snake(GameObject):
    """Класс змейки."""

    def __init__(self):
        """Инициализирует змейку с начальной позицией."""
        super().__init__(SNAKE_COLOR)
        self.length = 1
        self.direction = RIGHT
        self.next_direction = None
        self.last = None
        self.positions = [self.position]


    def get_head_position(self):
        """Возвращает позицию головы змейки."""
        return self.positions[0]

    def draw(self, surface):
        """Отрисовывает змейку на поверхности."""
        for segment in self.positions:
            rect = pg.Rect(
                segment,
                (GRID_SIZE, GRID_SIZE)
            )
            pg.draw.rect(surface, self.body_color, rect)
            pg.draw.rect(surface, BORDER_COLOR, rect, 1)

    def update_direction(self):
        """Обновляет направление движения змейки."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self, grow=False):
        """Перемещает змейку в заданном направлении."""
        self.update_direction()

        head_x, head_y = self.get_head_position()
        direct_x, direct_y = self.direction
        new_x = (head_x + (direct_x * GRID_SIZE)) % SCREEN_WIDTH
        new_y = (head_y + (direct_y * GRID_SIZE)) % SCREEN_HEIGHT
        if (new_x, new_y) in self.positions:
            self.reset()
        self.positions.insert(0, (new_x, new_y))
        if not grow:
            self.last = self.positions.pop()
        else:
            self.length += 1

    def reset(self):
        """Сбрасывает змейку в начальное состояние."""
        self.positions = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
        self.length = 1
        self.direction = RIGHT
        self.next_direction = None


def handle_keys(snake):
    """Обработка нажатий клавиш."""
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            raise SystemExit
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_UP and snake.direction != DOWN:
                snake.next_direction = UP
            elif event.key == pg.K_DOWN and snake.direction != UP:
                snake.next_direction = DOWN
            elif event.key == pg.K_LEFT and snake.direction != RIGHT:
                snake.next_direction = LEFT
            elif event.key == pg.K_RIGHT and snake.direction != LEFT:
                snake.next_direction = RIGHT


def render(screen, apple, snake):
    """Отрисовка игры."""
    screen.fill(BOARD_BACKGROUND_COLOR)
    apple.draw(screen)
    snake.draw(screen)
    pg.display.flip()


def main():
    """Основная функция игры."""
    pg.init()

    snake = Snake()
    apple = Apple(snake.positions)
    while True:
        # Обработка событий
        handle_keys(snake)
        snake.update_direction()
        if snake.get_head_position() == apple.position:
            snake.move(grow=True)
            apple.randomize_position(snake.position)
        else:
            snake.move()
        render(screen, apple, snake)
        clock.tick(SPEED)


if __name__ == '__main__':
    main()
