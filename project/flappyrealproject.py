import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
pygame.display.update()

WHITE = (255, 255, 255)
BLUE = (135, 206, 250)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)
                                       
background_img = pygame.image.load("project/background.png").convert_alpha()  
background_img = pygame.transform.scale(background_img, (WIDTH, HEIGHT))  
                                               
bird_img = pygame.image.load("project/bird.png").convert_alpha() 
bird_img = pygame.transform.scale(bird_img, (42, 38)) 


gravity = 0.45
bird_movement = 0   
bird_x = 50
bird_y = HEIGHT // 2 
bird_radius = 15 

pipe_width = 60  
pipe_gap = 160   
pipe_velocity = 4 
pipes = [] 

score = 0
font = pygame.font.SysFont("Arial", 30)  

clock = pygame.time.Clock()
FPS = 60

def create_pipe():
    height = random.randint(100, 400)
    return {'x': WIDTH, 'height': height, 'scored': False}

def draw_bird():                                          
    rect = bird_img.get_rect(center=(bird_x, int(bird_y))) 
    screen.blit(bird_img, rect)  

def draw_pipes():
    for pipe in pipes:     
        pygame.draw.rect(screen, GREEN, (pipe['x'], 0, pipe_width, pipe['height']))
        pygame.draw.rect(screen, GREEN, (pipe['x'], pipe['height'] + pipe_gap, pipe_width, HEIGHT)) 
       
def check_collision():
    if bird_y - bird_radius <= 0 or bird_y + bird_radius >= HEIGHT:   
        return True
    for pipe in pipes: 
        if pipe['x'] < bird_x + bird_radius < pipe['x'] + pipe_width: 
            if bird_y - bird_radius < pipe['height'] or bird_y + bird_radius > pipe['height'] + pipe_gap: 
                return True  
    return False        


running = True
spawn_pipe_timer = 0

while running:
    screen.blit(background_img,(0,0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN and (event.key == pygame.K_SPACE or event.key == pygame.K_UP):
            bird_movement = -8  


    bird_movement = bird_movement + gravity 
    bird_y = bird_y + bird_movement 

    #PiPe 
    spawn_pipe_timer = spawn_pipe_timer + 1  
    if spawn_pipe_timer > 90:    
        pipes.append(create_pipe())
        spawn_pipe_timer = 0   

    for pipe in pipes:
        pipe['x'] = pipe['x'] - pipe_velocity 

    #this willremove pipes that are out like behind the bird            
    pipes = [pipe for pipe in pipes if pipe['x'] + pipe_width > 0] 
    # Score update
    for pipe in pipes:
        if not pipe['scored'] and pipe['x'] + pipe_width < bird_x:     
            score = score + 1
            pipe['scored'] = True
            

    draw_bird()
    draw_pipes()

    #display score
    score_text = font.render(f"Score: {score}", True, BLACK)  
    screen.blit(score_text, (10, 10))

    if check_collision():
        game_over_text = font.render("Game Over! You played well", True, BLACK)
        screen.blit(game_over_text, (WIDTH //2 - 150, HEIGHT//2))
        pygame.display.update()
        pygame.time.wait(2000)     
        break

    pygame.display.update()
    clock.tick(FPS)
