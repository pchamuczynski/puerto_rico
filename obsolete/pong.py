import pygame
import random

# Set up the game window
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
FPS = 60

# Set up the colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# Set up the paddles
PADDLE_WIDTH = 10
PADDLE_HEIGHT = 100
PADDLE_SPEED = 5

# Set up the ball
BALL_WIDTH = 10
BALL_HEIGHT = 10
BALL_SPEED = 5

class Paddle(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface([PADDLE_WIDTH, PADDLE_HEIGHT])
        self.image.fill(WHITE)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = 0
        
    def update(self):
        self.rect.y += self.speed
        
        if self.rect.y < 0:
            self.rect.y = 0
        elif self.rect.y > WINDOW_HEIGHT - PADDLE_HEIGHT:
            self.rect.y = WINDOW_HEIGHT - PADDLE_HEIGHT

class Ball(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface([BALL_WIDTH, BALL_HEIGHT])
        self.image.fill(WHITE)
        self.rect = self.image.get_rect()
        self.reset()
        
    def reset(self):
        self.rect.x = WINDOW_WIDTH / 2
        self.rect.y = WINDOW_HEIGHT / 2
        self.speed_x = random.choice([-BALL_SPEED, BALL_SPEED])
        self.speed_y = random.choice([-BALL_SPEED, BALL_SPEED])
        
    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        
        if self.rect.y < 0 or self.rect.y > WINDOW_HEIGHT - BALL_HEIGHT:
            self.speed_y = -self.speed_y
            
        if pygame.sprite.collide_rect(self, paddle_left) or pygame.sprite.collide_rect(self, paddle_right):
            self.speed_x = -self.speed_x
            
        if self.rect.x < 0:
            self.reset()
            score_right.increase()
        elif self.rect.x > WINDOW_WIDTH - BALL_WIDTH:
            self.reset()
            score_left.increase()

class Score(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.score = 0
        self.font = pygame.font.Font(None, 50)
        self.image = self.font.render(str(self.score), True, WHITE)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
    def increase(self):
        self.score += 1
        self.image = self.font.render(str(self.score), True, WHITE)

# Initialize Pygame
pygame.init()
pygame.display.set_caption("Pong")
clock = pygame.time.Clock()

# Set up the game window
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

# Set up the sprites
paddle_left = Paddle(20, WINDOW_HEIGHT / 2 - PADDLE_HEIGHT / 2)
paddle_right = Paddle(WINDOW_WIDTH - PADDLE_WIDTH - 20, WINDOW_HEIGHT / 2 - PADDLE_HEIGHT / 2)
ball = Ball()
score_left = Score(WINDOW_WIDTH / 2 - 50, 20)
score_right = Score(WINDOW_WIDTH / 2 + 25, 20)

# Set up the sprite groups
all_sprites = pygame.sprite.Group()
all_sprites.add(paddle_left, paddle_right, ball, score_left, score_right)

# Game loop
running = True
while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                paddle_left.speed = -PADDLE_SPEED
            elif event.key == pygame.K_s:
                paddle_left.speed = PADDLE_SPEED
            elif event.key == pygame.K_UP:
                paddle_right.speed = -PADDLE_SPEED
            elif event.key == pygame.K_DOWN:
                paddle_right.speed = PADDLE_SPEED
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_w and paddle_left.speed < 0:
                paddle_left.speed = 0
            elif event.key == pygame.K_s and paddle_left.speed > 0:
                paddle_left.speed = 0
            elif event.key == pygame.K_UP and paddle_right.speed < 0:
                paddle_right.speed = 0
            elif event.key == pygame.K_DOWN and paddle_right.speed > 0:
                paddle_right.speed = 0

    # Update the sprites
    all_sprites.update()

    # Draw the sprites
    screen.fill(BLACK)
    pygame.draw.line(screen, WHITE, [WINDOW_WIDTH / 2, 0], [WINDOW_WIDTH / 2, WINDOW_HEIGHT], 5)
    all_sprites.draw(screen)

    # Flip the display
    pygame.display.flip()

    # Limit the frame rate
    clock.tick(FPS)

# Quit Pygame
pygame.quit()