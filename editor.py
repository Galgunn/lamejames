import pygame, sys
from scripts.utils import SCREEN_SIZE, load_image, load_images
from scripts.editor_states.new_scene import NewScene

pygame.init()

class Editor():
    def __init__(self):
        self.screen:pygame.Surface = pygame.display.set_mode(SCREEN_SIZE)
        self.display:pygame.Surface = pygame.Surface(SCREEN_SIZE)
        self.clock:pygame.time.Clock = pygame.time.Clock()
        self.running:bool = True
        self.state_stack:list = []
        self.assets:dict = {
            'characters_far': load_images('characters_far'),
            'characters_close': load_images('characters_close'),
            'backgrounds': load_images('backgrounds'),
            'evidence_far': load_images('evidence_far'),
            'evidence_close': load_images('evidence_close'),
            'util': load_images('util') 
        }
        new_scene = NewScene(self)
        new_scene.enter_state()

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    pygame.quit()
                    sys.exit()
                elif self.state_stack:
                    self.state_stack[-1].handle_event(event)
            self.update()
            self.render()
            pygame.display.flip()
            self.clock.tick(60)

    def update(self):
        self.state_stack[-1].update()

    def render(self):
        self.state_stack[-1].render(self.display)
        self.screen.blit(self.display, (0, 0))

if __name__ == "__main__":
    Editor().run()