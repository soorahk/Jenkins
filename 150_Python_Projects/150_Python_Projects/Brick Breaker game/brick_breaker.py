import pygame
from pygame.locals import *

pygame.init()

# Defining game window size and font
WINDOW_WIDTH = 500
WINDOW_HEIGHT = 500

game_window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('Brickstroy')

game_font = pygame.font.SysFont('Arial', 30)

# Defining colors for the bricks and other elements
ORANGE_BRICK = (255, 100, 10)
WHITE_BRICK = (255, 255, 255)
GREEN_BRICK = (0, 255, 0)
BLACK_COLOR = (0, 0, 0)

# Game settings
ROWS = 6
COLUMNS = 6
clock = pygame.time.Clock()
FRAME_RATE = 60
ball_in_motion = False
game_status = 0
player_score = 0

class Ball:
    '''Class for creating and handling the ball behavior'''

    def __init__(self, x, y):
        self.radius = 10
        self.x = x - self.radius
        self.y = y - 50
        self.rect = Rect(self.x, self.y, self.radius * 2, self.radius * 2)
        self.x_speed = 4
        self.y_speed = -4
        self.max_speed = 5
        self.game_status = 0

    def move(self):
        collision_threshold = 5
        bricks = BrickWall.bricks
        all_bricks_destroyed = True
        row_counter = 0

        for row in bricks:
            brick_counter = 0
            for brick in row:
                # Check collision with bricks
                if self.rect.colliderect(brick[0]):
                    if abs(self.rect.bottom - brick[0].top) < collision_threshold and self.y_speed > 0:
                        self.y_speed *= -1

                    if abs(self.rect.top - brick[0].bottom) < collision_threshold and self.y_speed < 0:
                        self.y_speed *= -1
                    if abs(self.rect.right - brick[0].left) < collision_threshold and self.x_speed > 0:
                        self.x_speed *= -1
                    if abs(self.rect.left - brick[0].right) < collision_threshold and self.x_speed < 0:
                        self.x_speed *= -1

                    if bricks[row_counter][brick_counter][1] > 1:
                        bricks[row_counter][brick_counter][1] -= 1
                    else:
                        bricks[row_counter][brick_counter][0] = (0, 0, 0, 0)

                if bricks[row_counter][brick_counter][0] != (0, 0, 0, 0):
                    all_bricks_destroyed = False
                brick_counter += 1
            row_counter += 1

        if all_bricks_destroyed:
            self.game_status = 1

        # Check for collision with walls
        if self.rect.left < 0 or self.rect.right > WINDOW_WIDTH:
            self.x_speed *= -1

        if self.rect.top < 0:
            self.y_speed *= -1
        if self.rect.bottom > WINDOW_HEIGHT:
            self.game_status = -1

        # Check for collision with the paddle
        if self.rect.colliderect(player_paddle):
            if abs(self.rect.bottom - player_paddle.rect.top) < collision_threshold and self.y_speed > 0:
                self.y_speed *= -1
                self.x_speed += player_paddle.direction
                if self.x_speed > self.max_speed:
                    self.x_speed = self.max_speed
                elif self.x_speed < 0 and self.x_speed < -self.max_speed:
                    self.x_speed = -self.max_speed
                else:
                    self.x_speed *= -1

        self.rect.x += self.x_speed
        self.rect.y += self.y_speed

        return self.game_status

    def draw(self):
        pygame.draw.circle(game_window, (0, 0, 255), (self.rect.x + self.radius, self.rect.y + self.radius), self.radius)
        pygame.draw.circle(game_window, (255, 255, 255), (self.rect.x + self.radius, self.rect.y + self.radius), self.radius, 1)

    def reset(self, x, y):
        self.radius = 10
        self.x = x - self.radius
        self.y = y - 50
        self.rect = Rect(self.x, self.y, self.radius * 2, self.radius * 2)
        self.x_speed = 4
        self.y_speed = -4
        self.max_speed = 5
        self.game_status = 0

class BrickWall:
    '''Class for creating and managing the brick wall'''

    def __init__(self):
        self.width = WINDOW_WIDTH // COLUMNS
        self.height = 40

    def create_bricks(self):
        self.bricks = []
        for row in range(ROWS):
            brick_row = []
            for col in range(COLUMNS):
                x_brick = col * self.width
                y_brick = row * self.height
                rect = pygame.Rect(x_brick, y_brick, self.width, self.height)
                # Assign durability to the bricks based on row
                if row < 2:
                    durability = 3
                elif row < 4:
                    durability = 2
                else:
                    durability = 1

                brick_row.append([rect, durability])
            self.bricks.append(brick_row)

    def draw_bricks(self):
        for row in self.bricks:
            for brick in row:
                if brick[1] == 3:
                    brick_color = ORANGE_BRICK
                elif brick[1] == 2:
                    brick_color = WHITE_BRICK
                else:
                    brick_color = GREEN_BRICK

                pygame.draw.rect(game_window, brick_color, brick[0])
                pygame.draw.rect(game_window, BLACK_COLOR, brick[0], 1)

class Paddle:
    '''Class to create and control the player paddle'''

    def __init__(self):
        self.height = 20
        self.width = int(WINDOW_WIDTH / COLUMNS)
        self.x = int((WINDOW_WIDTH / 2) - (self.width / 2))
        self.y = WINDOW_HEIGHT - (self.height * 2)
        self.speed = 8
        self.rect = Rect(self.x, self.y, self.width, self.height)
        self.direction = 0

    def move(self):
        self.direction = 0
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
            self.direction = -1
        if keys[pygame.K_RIGHT] and self.rect.right < WINDOW_WIDTH:
            self.rect.x += self.speed
            self.direction = 1

    def draw(self):
        pygame.draw.rect(game_window, (0, 0, 255), self.rect)
        pygame.draw.rect(game_window, (255, 255, 255), self.rect, 1)

    def reset(self):
        self.height = 20
        self.width = int(WINDOW_WIDTH / COLUMNS)
        self.x = int((WINDOW_WIDTH / 2) - (self.width / 2))
        self.y = WINDOW_HEIGHT - (self.height * 2)
        self.speed = 8
        self.rect = Rect(self.x, self.y, self.width, self.height)
        self.direction = 0

def display_text(text, font, color, x, y):
    '''Function to display text on the game window'''
    image = font.render(text, True, color)
    game_window.blit(image, (x, y))

# Create the brick wall
BrickWall = BrickWall()
BrickWall.create_bricks()

# Define the player paddle
player_paddle = Paddle()

# Define the ball
ball = Ball(player_paddle.x + (player_paddle.width // 2), player_paddle.y - player_paddle.height)

# Main game loop
running = True
while running:
    clock.tick(FRAME_RATE)
    game_window.fill(BLACK_COLOR)              # Set background color
    BrickWall.draw_bricks()                    # Draw bricks
    player_paddle.draw()                       # Draw player paddle
    ball.draw()                                # Draw ball

    if ball_in_motion:
        player_paddle.move()
        game_status = ball.move()
        if game_status != 0:
            ball_in_motion = False

    # Display game status or instructions
    if not ball_in_motion:
        if game_status == 0:
            display_text('CLICK ANYWHERE TO START', game_font, WHITE_BRICK, 90, WINDOW_HEIGHT // 2 + 100)
        elif game_status == 1:
            display_text('YOU WON!', game_font, WHITE_BRICK, 180, WINDOW_HEIGHT // 2 + 50)
            display_text('CLICK ANYWHERE TO RESTART', game_font, WHITE_BRICK, 90, WINDOW_HEIGHT // 2 + 100)
        elif game_status == -1:
            display_text('GAME OVER!', game_font, WHITE_BRICK, 180, WINDOW_HEIGHT // 2 + 50)
            display_text('CLICK ANYWHERE TO RESTART', game_font, WHITE_BRICK, 90, WINDOW_HEIGHT // 2 + 100)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN and not ball_in_motion:
            ball_in_motion = True
            ball.reset(player_paddle.x + (player_paddle.width // 2), player_paddle.y - player_paddle.height)
            player_paddle.reset()
            BrickWall.create_bricks()

    pygame.display.update()

pygame.quit()
