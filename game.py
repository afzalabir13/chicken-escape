import pygame
import random

screen_size = [360, 600]
screen = pygame.display.set_mode(screen_size)

background = pygame.image.load('background.png')
user = pygame.image.load('user.png')
chicken = pygame.image.load('chicken.png')

def random_offset():
    return -1*random.randint(100, 1500)

chicken_y = [random_offset(), random_offset(), random_offset()]
user_x = 150

def update_chicken_position(idx):
    if chicken_y[idx] > 600:
        chicken_y[idx] = random_offset()
    else:
        chicken_y[idx] = chicken_y[idx] + 5

keep_alive = True
clock = pygame.time.Clock()
while keep_alive:
    pygame.event.get()
    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT] and user_x < 280:
        user_x = user_x + 10
    elif keys[pygame.K_LEFT] and user_x > 0:
        user_x = user_x - 10

    update_chicken_position(0)
    update_chicken_position(1)
    update_chicken_position(2)

    screen.blit(background, [0, 0])
    screen.blit(user, [user_x, 520])
    screen.blit(chicken, [0, chicken_y[0]])
    screen.blit(chicken, [150, chicken_y[1]])
    screen.blit(chicken, [280, chicken_y[2]])

    if chicken_y[0] > 500 and user_x < 70:
        print("Crash with chicken 1")
    if chicken_y[2] > 500 and user_x > 220:
        print("Crash with chicken 3")


    pygame.display.update()
    clock.tick(60)