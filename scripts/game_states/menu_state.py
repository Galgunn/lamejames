import pygame
from scripts.state import State
from scripts.cursor import Cursor
from scripts.utils import SCREEN_SIZE, FONT

class UIMenu(State):
    def __init__(self, game):
        super().__init__(game)
        self.ui_screen:pygame.Surface

        self.ui_screen = pygame.Surface((SCREEN_SIZE[0] // 2, SCREEN_SIZE[1] // 2))

    def update(self):
        mpos:tuple
        mpos = pygame.mouse.get_pos()

    def render(self, surf):
        self.prev_state.render()
        self.ui_screen.blit(FONT.render('testing', False, (0, 0, 0)))
        surf.blit(self.ui_screen, (0, 0))

