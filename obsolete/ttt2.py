#!/usr/bin/env python3

import pygame
import random
import math

# Initialize Pygame
pygame.init()

# Set up the game window
WIDTH = 800
HEIGHT = 400
FPS = 60

# Define colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# Set up the game window
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Squash")

clock = pygame.time.Clock()

# Define the game elements
BALL_RADIUS = 10
BALL_SPEED = 3
BALL_ACC = 0.05
PADDLE_WIDTH = 10
PADDLE_HEIGHT = 60
PADDLE_SPEED = 5

ball_x = WIDTH // 2
ball_y = HEIGHT // 2
ball_dx = random.choice([-1, 1]) * BALL_SPEED
ball_dy = random.choice([-1, 1]) * BALL_SPEED

player_paddle = pygame.Rect(20, HEIGHT // 2 - PADDLE_HEIGHT // 2, PADDLE_WIDTH, PADDLE_HEIGHT)
computer_paddle = pygame.Rect(WIDTH - 30, HEIGHT // 2 - PADDLE_HEIGHT // 2, PADDLE_WIDTH, PADDLE_HEIGHT)

score_player = 0
score_computer = 0
font = pygame.font.Font(None, 36)

# Game loop
running = True
while running:
    # Process events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move the player paddle
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] and player_paddle.y > 0:
        player_paddle.y -= PADDLE_SPEED
    if keys[pygame.K_DOWN] and player_paddle.y < HEIGHT - PADDLE_HEIGHT:
        player_paddle.y += PADDLE_SPEED

    # Move the computer paddle automatically
    if ball_y < computer_paddle.y + PADDLE_HEIGHT // 2:
        computer_paddle.y -= PADDLE_SPEED
    if ball_y > computer_paddle.y + PADDLE_HEIGHT // 2:
        computer_paddle.y += PADDLE_SPEED

    # Move the ball
    ball_x += ball_dx
    ball_y += ball_dy

    # Bounce the ball off the walls
    if ball_y < BALL_RADIUS or ball_y > HEIGHT - BALL_RADIUS:
        ball_dy *= -1

    # Bounce the ball off the paddles
    if player_paddle.colliderect(pygame.Rect(ball_x - BALL_RADIUS, ball_y - BALL_RADIUS, BALL_RADIUS * 2, BALL_RADIUS * 2)):
        ball_dx *= -1
        angle = math.radians((ball_y - player_paddle.centery) / (PADDLE_HEIGHT / 2) * 60)
        ball_dy = BALL_SPEED * math.sin(angle)
        ball_dy *= -1 if ball_dy < 0 else 1
        ball_dy += random.uniform(-0.5, 0.5)
        ball_dx += BALL_ACC * (1 if ball_dx > 0 else -1)
    if computer_paddle.colliderect(pygame.Rect(ball_x - BALL_RADIUS, ball_y - BALL_RADIUS, BALL_RADIUS * 2, BALL_RADIUS * 2)):
        ball_dx *= -1
        angle = math.radians((ball_y - computer_paddle.centery) / (PADDLE_HEIGHT / 2 ) * 60)
        ball_dy = BALL_SPEED * math.sin(angle)
        ball_dy *= -1 if ball_dy < 0 else 1
        ball_dy += random.uniform(-0.5, 0.5)
        ball_dx -= BALL_ACC * (1 if ball_dx > 0 else -1)

    # Check if the ball went out of bounds
    if ball_x < 0:
        score_computer += 1
        ball_x = WIDTH // 2
        ball_y = HEIGHT // 2
        ball_dx = random.choice([-1, 1]) * BALL_SPEED
        ball_dy = random.choice([-1, 1]) * BALL_SPEED
    if ball_x > WIDTH:
        score_player += 1
        ball_x = WIDTH // 2
        ball_y = HEIGHT // 2
        ball_dx = random.choice([-1, 1]) * BALL_SPEED
        ball_dy = random.choice([-1, 1]) * BALL_SPEED

    # Clear the screen
    window.fill(BLACK)

    # Draw the ball
    pygame.draw.circle(window, WHITE, (int(ball_x), int(ball_y)), BALL_RADIUS)

    # Draw the paddles
    pygame.draw.rect(window, WHITE, player_paddle)
    pygame.draw.rect(window, WHITE, computer_paddle)

    # Draw the score
    score_text = font.render(f"{score_player} : {score_computer}", True, WHITE)
    score_rect = score_text.get_rect(center=(WIDTH // 2, 50))
    window.blit(score_text, score_rect)

    # Update the display
    pygame.display.flip()

    # Limit the frame rate
    clock.tick(FPS)

# Quit the game
pygame.quit()
