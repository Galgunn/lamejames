import pygame, sys, pygame_gui
from scripts.scenemap import Scenemap
from scripts.game_states.menu_state import UIMenu
from scripts.utils import SCREEN_SIZE, load_images, get_file_names, BASE_IMG_PATH, FONT

pygame.init()

class Editor():
    def __init__(self):
        '''
        param self.surf_list -> a list of types of assets in self.assets
        '''
        # Anotate variables
        self.screen: pygame.Surface
        self.display: pygame.Surface
        self.clock: pygame.time.Clock
        self.running: bool
        self.assets: dict
        self.scenemap: Scenemap
        self.surf_list: list
        self.bg_list: list
        self.surf_type: int
        self.surf_variant:int
        self.left_click: bool
        self.right_click: bool
        self.shift: bool
        self.ctrl:bool
        self.scene_name: str
        self.bg: str
        self.state_stack: list

        # Initializing variables
        pygame.display.set_caption('Scene Editor')
        self.screen = pygame.display.set_mode((SCREEN_SIZE[0], SCREEN_SIZE[1]))
        self.display = pygame.Surface((SCREEN_SIZE[0], SCREEN_SIZE[1]))
        self.clock = pygame.time.Clock()
        self.running = True
        self.assets = {
            'characters_far': load_images('characters_far'),
            'characters_close': load_images('characters_close'),
            'backgrounds': load_images('backgrounds'),
            'evidence_far': load_images('evidence_far'),
            'evidence_close': load_images('evidence_close'),
            'bg_interactables': load_images('bg_interactables') 
        }
        self.scenemap = Scenemap(self)
        self.surf_list = []
        self.bg_list = []
        for type in self.assets:
            if type == 'backgrounds':
                self.bg_list.append(type)
                continue
            self.surf_list.append(type)
        self.surf_type = 0
        self.surf_variant = 0
        self.bg_variant = 0

        self.left_click = False
        self.right_click = False
        self.shift = False
        self.ctrl = False

        self.scene_name = 'untitled'
        self.bg = 'none'
        self.state_stack = []

        # print(self.assets['backgrounds'])

    def run(self):
        while self.running:
            self.display.fill((255, 255, 255))
            self.scenemap.render(self.display)

            current_surf_img = self.assets[self.surf_list[self.surf_type]][self.surf_variant].copy()
            current_surf_img.set_alpha(100)

            mpos = pygame.mouse.get_pos()
            self.display.blit(current_surf_img, mpos)

            if self.left_click:
                pass

            if self.right_click:
                for asset in self.scenemap.scene_map.copy():
                    asset_surf:pygame.Surface = self.assets[asset['type']][asset['variant']]
                    asset_rect:pygame.FRect = pygame.FRect(asset['pos'][0], asset['pos'][1], asset_surf.get_width(), asset_surf.get_height())
                    if asset_rect.collidepoint(mpos):
                        self.scenemap.scene_map.remove(asset)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1: # Left click
                        self.left_click = True
                        asset_type = self.surf_list[self.surf_type]
                        if asset_type == 'bg_interactables':
                            next_scene_name:str = 'none'
                            scenes:list = get_file_names('assets/scenes')
                        else:
                            self.scenemap.scene_map.append({
                                'name': get_file_names(BASE_IMG_PATH + str(self.surf_list[self.surf_type]), '_')[self.surf_variant],
                                'type': self.surf_list[self.surf_type],
                                'subtype': self.surf_list[self.surf_type].split('_')[0],
                                'variant': self.surf_variant, 
                                'pos': (mpos[0], mpos[1]), 
                                'size': pygame.Surface.get_size(self.assets[self.surf_list[self.surf_type]][self.surf_variant])
                            })
                        # print(self.scenemap.scene_map)
                    if event.button == 3: # Right click
                        self.right_click = True
                    if self.shift:
                        if event.button == 4:
                            self.surf_type = (self.surf_type - 1) % len(self.surf_list)
                            self.surf_variant = 0
                        if event.button == 5:
                            self.surf_type = (self.surf_type + 1) % len(self.surf_list)
                            self.surf_variant = 0
                    else:
                        if event.button == 4:
                            self.surf_variant = (self.surf_variant - 1) % len(self.assets[self.surf_list[self.surf_type]])
                        if event.button == 5:
                            self.surf_variant = (self.surf_variant + 1) % len(self.assets[self.surf_list[self.surf_type]])
                
                if event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1:
                        self.left_click = False
                    if event.button == 3:
                        self.right_click = False
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
                        self.shift = True
                    if event.key == pygame.K_LCTRL or event.key == pygame.K_RCTRL:
                        self.ctrl = True

                    if event.key == pygame.K_m:
                        # scene_name:str = 'untitled'
                        # bg:str = 'none'
                        backgrounds:list = get_file_names(BASE_IMG_PATH + 'backgrounds')
                        scenes: list = get_file_names('assets/scenes')
                        backgrounds.insert(0, 'none')
                        ui_menu = UIMenu(self)
                        ui_menu.enter_state()
                                
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
                        self.shift = False
                    if event.key == pygame.K_LCTRL or event.key == pygame.K_RCTRL:
                        self.ctrl = False

            self.draw_text('testing', (50, 50))
            self.screen.blit(self.display, (0, 0))
            pygame.display.update()
            self.clock.tick(60)

    def draw_text(self, text:str, pos:tuple):
        self.display.blit(FONT.render(text, False, (0, 0, 0)), pos)

Editor().run()
