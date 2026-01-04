import pygame
import random

pygame.init()

screen_width=800
screen_height=600
screen=pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("my square game")

WHITE=(255,255,255)
BLACK=(0,0,0)
BLUE=(50,150,255)
RED=(255,50,50)

player_x=400
player_y=300
player_w=50
player_h=50
move_speed=7

enemies_list=[]

for count in range(5):
    ex=random.randint(0,screen_width-40)
    ey=random.randint(0,screen_height-40)
    speedx=random.randint(-4,4)
    speedy=random.randint(-4,4)
    if speedx==0:
        speedx=2
    if speedy==0:
        speedy=2
    enemies_list.append({'x':ex,'y':ey,'sx':speedx,'sy':speedy})

score=0
font=pygame.font.Font(None,36)

game_on=True
fps=pygame.time.Clock()

while game_on:
    for ev in pygame.event.get():
        if ev.type==pygame.QUIT:
            game_on=False
    
    key_press=pygame.key.get_pressed()
    
    if key_press[pygame.K_LEFT]:
        player_x=player_x-move_speed
    if key_press[pygame.K_RIGHT]:
        player_x=player_x+move_speed
    if key_press[pygame.K_UP]:
        player_y=player_y-move_speed
    if key_press[pygame.K_DOWN]:
        player_y=player_y+move_speed
    
    if player_x<0:
        player_x=0
    if player_x>screen_width-player_w:
        player_x=screen_width-player_w
    if player_y<0:
        player_y=0
    if player_y>screen_height-player_h:
        player_y=screen_height-player_h
    
    for e in enemies_list:
        e['x']=e['x']+e['sx']
        e['y']=e['y']+e['sy']
        
        if e['x']<=0 or e['x']>=screen_width-40:
            e['sx']=-e['sx']
        if e['y']<=0 or e['y']>=screen_height-40:
            e['sy']=-e['sy']
        
        if (player_x<e['x']+40 and player_x+player_w>e['x'] and 
            player_y<e['y']+40 and player_y+player_h>e['y']):
            print(f"game over! final score: {score}")
            game_on=False
    
    score=score+1
    
    screen.fill(WHITE)
    
    pygame.draw.rect(screen,BLUE,(player_x,player_y,player_w,player_h))
    
    for e in enemies_list:
        pygame.draw.rect(screen,RED,(e['x'],e['y'],40,40))
    
    score_text=font.render(f"Score: {score}",True,BLACK)
    screen.blit(score_text,(10,10))
    
    pygame.display.flip()
    fps.tick(60)

pygame.quit()