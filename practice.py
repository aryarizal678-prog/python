#username_register = input("Enter your username to register: ")
#password_register= input("Enter your password to register: ")
#if len(password_register) <= 5:
 #   print("your password is weak")
#else:
 #   print("your password is strong")

#import getpass    
#users={"username":"arya","password":"arya123"}
#username_input=input("Enter your username to login:")
#password_input=getpass.getpass("Enter your password to login:")
#if users["username"]==username_input and users["password"]==password_input:
 #           print("login successful")
#else:
 #print("login failed")


import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock() 

player_size = 40
player_x = WIDTH // 2
player_y = HEIGHT // 2
player_speed = 5

enemy_size = 40
enemy_x = 100
enemy_y = 100
enemy_speed = 2

running = True

while running:
    clock.tick(60)  

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x -= player_speed
    if keys[pygame.K_RIGHT]:
        player_x += player_speed
    if keys[pygame.K_UP]:
        player_y -= player_speed
    if keys[pygame.K_DOWN]:
        player_y += player_speed

    
    player_x = max(0, min(WIDTH - player_size, player_x))
    player_y = max(0, min(HEIGHT - player_size, player_y))


    if enemy_x < player_x:
        enemy_x += enemy_speed
    if enemy_x > player_x:
        enemy_x -= enemy_speed
    if enemy_y < player_y:
        enemy_y += enemy_speed
    if enemy_y > player_y:
        enemy_y -= enemy_speed

    screen.fill((255, 255, 255))
    pygame.draw.rect(screen, (0, 120, 255), (player_x, player_y, player_size, player_size))
    pygame.draw.rect(screen, (255, 50, 50), (enemy_x, enemy_y, enemy_size, enemy_size))
    pygame.display.update()

pygame.quit()
sys.exit()