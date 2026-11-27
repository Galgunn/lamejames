import pygame
from scripts.utils import SCREEN_SIZE, SCREEN_CENTER, draw_text
from scripts.state import State

class HelpMenu(State):
    def __init__(self, editor):
        super().__init__(editor)
        self.editor = editor
        self.display:pygame.Surface = pygame.Surface((SCREEN_SIZE[0] // 2, SCREEN_SIZE[1] // 2))
        self.ctrl:bool = False
        self.text_shortcuts:list = [
            draw_text('Back -> esc'), 
            draw_text('Save scene -> ctrl + s'),
            draw_text('Load scene -> ctrl + o'),
            draw_text('Change background -> ctrl + b')
        ]

    def handle_event(self, event:pygame.Event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.exit_state()
        #     if event.key == pygame.K_LCTRL or event.key == pygame.K_RCTRL:
        #         self.ctrl = True

        #     # if self.ctrl:
        #     #     if event.key == pygame.K_s:
        #     #         scene_name = str(input('Saving - enter scene name: '))
        #     #     elif event.key == pygame.K_o:
        #     #         scene_name = str(input('Loading - enter scene name: '))
        #     #     elif event.key == pygame.K_b:
        #     #         selected_background = str(input('Enter background name: '))

        # if event.type == pygame.KEYUP:
        #     if event.key == pygame.K_LCTRL or event.key == pygame.K_RCTRL:
        #         self.ctrl = False

        # if self.ctrl:
        #     if event.key == pygame.K_s:
        #         scene_name = str(input('Saving - enter scene name: '))
        #     elif event.key == pygame.K_o:
        #         scene_name = str(input('Loading - enter scene name: '))
        #     elif event.key == pygame.K_b:
        #         selected_background = str(input('Enter background name: '))

    def render(self, surf:pygame.Surface):
        self.prev_state.render(surf)
        self.display.fill((100, 100, 100))
        y:int = 0
        for shortcut in self.text_shortcuts:
            pos:tuple = (((self.display.get_width() / 2) - (shortcut.get_width() / 2)), y)
            self.display.blit(shortcut, pos)
            y += shortcut.get_height()
        surf.blit(self.display, (SCREEN_CENTER[0] - (self.display.get_width() / 2), SCREEN_CENTER[1] - (self.display.get_height() / 2)))