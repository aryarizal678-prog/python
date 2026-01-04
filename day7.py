#from datetime import datetime
#now=datetime.now()
#print(now)
#print(now.strftime("%Y-%m-%d %H:%M:%S"))

#import os
#print (os.getcwd())
#create a directory
#os.mkdir("logs")
#check if file or folder exists
#print(os.path.exists("logs"))

#import sys
#print(sys.argv)
#import pygame
#print(pygame.__version__)

import pygame

pygame.init()
screen=pygame.display.set_mode((800,600))
pygame.display.set_caption("Game")
clock=pygame.time.Clock()
WHITE=(255,255,255)
BLUE=(0,0,255)
player_x, player_y=0,0
running=True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
         running=False
    screen.fill(WHITE)
    if pygame.key.get_pressed()[pygame.K_LEFT]:
       player_x-=1
    if pygame.key.get_pressed()[pygame.K_RIGHT]:
       player_x+=1
    if pygame.key.get_pressed()[pygame.K_UP]:
       player_y-=1
    if pygame.key.get_pressed()[pygame.K_DOWN]:
       player_y+=1        
    pygame.draw.rect(screen,BLUE,(player_x,player_y,100,100))
    pygame.display.update()
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
