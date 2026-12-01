import pygame, sys

pygame.init()

screen:pygame.Surface = pygame.display.set_mode((1280, 720))
clock:pygame.time.Clock = pygame.time.Clock()
running:bool = True

mpos:tuple = pygame.mouse.get_pos()
left_click:bool = False
start_pos:tuple = (0, 0)
end_pos:tuple = (0, 0)
rects:list = []
start_x:int = 0
start_y:int = 0
end_x:int = 0
end_y:int = 0
x:int = 0
y:int = 0
width:int = 0
height:int = 0


while running:
    # Update
    mpos = pygame.mouse.get_pos()

    # Render    
    screen.fill((255, 255, 255))
    if left_click:
        end_pos = mpos
        # pygame.draw.line(screen, (0, 0, 0), start_pos, end_pos, 3)
        pygame.draw.rect(screen, (0, 0, 0), pygame.draw.line(screen, (0, 0, 0), start_pos, end_pos), 3)
    for rect in rects:
        pygame.draw.rect(screen, (0, 0, 0), rect, 1)


    # Event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1: # Left click
                left_click = True
                start_pos = mpos
        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                left_click = False
                rects.append(pygame.draw.line(screen, (0, 0, 0), start_pos, end_pos))
                print(rects)
                print(end_pos)

    pygame.display.flip()
    clock.tick(60)