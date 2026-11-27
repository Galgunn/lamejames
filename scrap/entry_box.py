import pygame, sys

pygame.init()

class LabelBox():
    def __init__(self, text:str, pos:tuple, size:int=20):
        self.text:str = text
        self.font:pygame.Font = pygame.font.SysFont('consolas', size)
        # self.font:pygame.Font = FONT
        self.pos = pos
        self.font_surf:pygame.Surface = self.font.render(self.text, True, (0, 0, 0))

    def render(self, surf:pygame.Surface):
        surf.blit(self.font_surf, self.pos)

class EntryBox():
    def __init__(self, pos:tuple, size:int=20, text_color:tuple=(0, 0, 0)):
        self.text_color = text_color
        self.user_text:str = ''
        self.font:pygame.Font = pygame.font.SysFont('consolas', size)
        self.entry_surf:pygame.Surface = self.font.render(self.user_text, True, self.text_color)
        self.entry_rect:pygame.FRect = pygame.FRect(pos[0], pos[1], 250, size + 5)
        self.color_passive:tuple = (240, 240, 240)
        self.color_active:tuple = (20, 20, 20)
        self.color:tuple = self.color_passive
        self.active:bool = False

    def update(self):
        self.entry_surf = self.font.render(self.user_text, True, self.text_color)

    def handle_event(self, event:pygame.event.Event, mpos:tuple):
        if event.type == pygame.MOUSEBUTTONUP:
            print(mpos)
            if self.entry_rect.collidepoint(mpos):
                print('we got mousebuttonup')
                self.active = True
                self.color = self.color_active
            else:
                self.active = False
                self.color = self.color_passive
        if event.type == pygame.KEYDOWN:
            if self.active:
                if event.key == pygame.K_BACKSPACE:
                    self.user_text = self.user_text[0:-1]
                else:
                    self.user_text += event.unicode

    def render(self, surf:pygame.Surface):
        pygame.draw.rect(surf, self.color, self.entry_rect, 1)
        surf.blit(self.entry_surf, (self.entry_rect.x + 2, self.entry_rect.y))

FONT:pygame.Font = pygame.font.SysFont('consolas', 20)

screen:pygame.Surface = pygame.display.set_mode((1280, 720))
clock:pygame.time.Clock = pygame.time.Clock()
running:bool = True
pygame.display.set_caption('testing')

text:str =''
font_surf:pygame.Surface = FONT.render(text, True, (0, 0, 0))
entry_rect:pygame.FRect = pygame.FRect(120, 140, 250, 25)
# entry_rect:pygame.FRect = font_surf.get_frect()
color_active:tuple = (20, 20, 20)
color_passive:tuple = (240, 240, 240) 
color:tuple = color_passive

active:bool = False

entry_box = EntryBox((500, 500))

while running:
    # Update screen, handle logic
    screen.fill((255, 255, 255))
    entry_box.update()
    mpos:tuple = pygame.mouse.get_pos()

    # font_surf = FONT.render(text, True, (0, 0, 0))
    # pygame.draw.rect(screen, color, entry_rect, 1)
    # screen.blit(font_surf, (entry_rect.x + 2, entry_rect.y))

    # enter_name_surf.render(screen, (100, 140))

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            sys.exit()
        entry_box.handle_event(event, mpos)
        # if event.type == pygame.MOUSEBUTTONUP:
        #     if entry_rect.collidepoint(mpos):
        #         active = True
        #         color = color_active
        #     else:
        #         active = False
        #         color = color_passive
        # if event.type == pygame.KEYDOWN:
        #     # print(event)
        #     if active:
        #         if event.key == pygame.K_BACKSPACE:
        #             text = text[0:-1]
        #         else:
        #             text += event.unicode

    entry_box.render(screen)
                    
    # Render onto screen
    pygame.display.flip()
    clock.tick(60)
