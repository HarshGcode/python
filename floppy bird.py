import sys
import random
import pygame

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 400, 600
FPS = 30
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Create the game window
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Floopy Bird")

# Load images
bird_image = pygame.image.load("bird.png")
pipe_image = pygame.image.load("pipe.png")

# Bird properties
bird_x = 50
bird_y = HEIGHT // 2
bird_speed = 5

# Pipe properties
pipe_width = 50
pipe_height = random.randint(150, 400)
pipe_x = WIDTH
pipe_y = random.randint(50, HEIGHT - pipe_height - 50)
pipe_speed = 5

# Gravity
gravity = 1
jump = -15

# Game loop
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_y += jump

    # Update bird position
    bird_y += gravity
    if bird_y > HEIGHT:
        bird_y = HEIGHT

    # Update pipe position
    pipe_x -= pipe_speed
    if pipe_x < -pipe_width:
        pipe_x = WIDTH
        pipe_height = random.randint(150, 400)
        pipe_y = random.randint(50, HEIGHT - pipe_height - 50)

    # Check for collision
    if (
        bird_x < pipe_x + pipe_width
        and bird_x + bird_image.get_width() > pipe_x
        and bird_y < pipe_y + pipe_height
        and bird_y + bird_image.get_height() > pipe_y
    ):
        print("Game Over!")
        pygame.quit()
        sys.exit()

    # Draw everything
    screen.fill(WHITE)
    screen.blit(bird_image, (bird_x, bird_y))
    screen.blit(pipe_image, (pipe_x, pipe_y))
    pygame.display.flip()

    # Set the frames per second
    clock.tick(FPS)
