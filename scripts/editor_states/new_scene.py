import pygame
from scripts.utils import SCREEN_SIZE, load_images, get_file_names, BASE_IMG_PATH, FONT, draw_text
from scripts.state import State
from scripts.scenemap import Scenemap
from scripts.editor_states.help_menu import HelpMenu

class NewScene(State):
    def __init__(self, editor):
        super().__init__(editor)
        self.editor = editor
        self.scenemap:Scenemap = Scenemap(self.editor)
        self.surf_list:list = []
        self.bg_list:list = []
        self.surf_type:int = 0
        self.surf_variant:int = 0
        self.current_asset_surf:pygame.Surface
        self.left_click:bool = False
        self.right_click:bool = False
        self.shift:bool = False
        self.ctrl:bool = False
        self.help_active:bool = False
        self.scene_name:str = 'untitled'
        self.bg:str = 'none'
        self.mpos:tuple
        self.text_shortcuts:list = [
            draw_text('Toggle off -> h'), 
            draw_text('Save scene -> ctrl + s'),
            draw_text('Load scene -> ctrl + o'),
            draw_text('Change background -> ctrl + b')
        ]

        for type in self.editor.assets:
            if type == 'backgrounds':
                self.bg_list.append(type)
                continue
            self.surf_list.append(type)

        pygame.display.set_caption('Scene Editor')

    def update(self):
        self.current_asset_surf = self.editor.assets[self.surf_list[self.surf_type]][self.surf_variant].copy()
        self.current_asset_surf.set_alpha(100)
        self.mpos = pygame.mouse.get_pos()

        if self.left_click:
            pass

        if self.right_click:
            for asset in self.scenemap.scene_map.copy():
                asset_surf:pygame.Surface = self.editor.assets[asset['type']][asset['variant']]
                asset_rect:pygame.FRect = pygame.FRect(asset['pos'][0], asset['pos'][1], asset_surf.get_width(), asset_surf.get_height())
                if asset_rect.collidepoint(self.mpos):
                    self.scenemap.scene_map.remove(asset)

    def handle_event(self, event:pygame.Event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            # Left click
            if event.button == 1:
                self.left_click = True
                asset_type = self.surf_list[self.surf_type]
                # Logic for adding a util door asset
                if asset_type == 'util':
                    existing_scenes:list = get_file_names('assets/scenes')
                    print(existing_scenes)
                    next_scene_name:str = str(input('Enter scene name which this leads to: '))
                    for scene in existing_scenes:
                        if scene == next_scene_name:
                            self.scenemap.scene_map.append(
                                {
                                    'name': get_file_names(BASE_IMG_PATH + str(self.surf_list[self.surf_type]), '_')[self.surf_variant],
                                    'type': self.surf_list[self.surf_type],
                                    'subtype': self.surf_list[self.surf_type].split('_')[0],
                                    'variant': self.surf_variant, 
                                    'pos': (self.mpos[0], self.mpos[1]), 
                                    'size': pygame.Surface.get_size(self.editor.assets[self.surf_list[self.surf_type]][self.surf_variant]),
                                    'next_scene': next_scene_name
                                }
                            )
                            break
                    else:
                        print(f"The scene '{next_scene_name}' does not exist. Try again.")
                else:
                    self.scenemap.scene_map.append({
                        'name': get_file_names(BASE_IMG_PATH + str(self.surf_list[self.surf_type]), '_')[self.surf_variant],
                        'type': self.surf_list[self.surf_type],
                        'subtype': self.surf_list[self.surf_type].split('_')[0],
                        'variant': self.surf_variant, 
                        'pos': (self.mpos[0], self.mpos[1]), 
                        'size': pygame.Surface.get_size(self.editor.assets[self.surf_list[self.surf_type]][self.surf_variant])
                    })
                # print(self.scenemap.scene_map)

            # Right click
            if event.button == 3:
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
                    self.surf_variant = (self.surf_variant - 1) % len(self.editor.assets[self.surf_list[self.surf_type]])
                if event.button == 5:
                    self.surf_variant = (self.surf_variant + 1) % len(self.editor.assets[self.surf_list[self.surf_type]])
        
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

            if event.key == pygame.K_h:
                if self.help_active:
                    self.help_active = False
                else:
                    self.help_active = True

            if self.ctrl:
                # Saving
                if event.key == pygame.K_s:
                    existing_scenes:list = get_file_names('assets/scenes')
                    scene_name = str(input('Saving - enter scene name: '))
                    for scene in existing_scenes:
                        if scene == scene_name:
                            self.scenemap.save(scene_name)
                            print(f"The scene '{scene_name}' has been updated!")
                            break
                    else:
                        self.scenemap.save(scene_name)
                        print(f"The scene '{scene_name}' has been saved!")

                # Loading
                elif event.key == pygame.K_o:
                    print(get_file_names('assets/scenes'))
                    scene_name = str(input('Loading - enter scene name: '))
                    try:
                        self.scenemap.load(scene_name)
                    except FileNotFoundError:
                        print(f"The scene '{scene_name}' has not been found.")
                    except:
                        print(f"The scene '{scene_name}' has another issue. Import traceback and call print_exc() for more info.")
                    else:
                        print(f"The scene '{scene_name}' has loaded succesfully!")

                # Changing backgrounds
                elif event.key == pygame.K_b:
                    backgrounds:list = get_file_names('assets/images/backgrounds')
                    print(backgrounds)
                    selected_background = str(input('Enter background name: '))
                    try:
                        bg_variant:int = backgrounds.index(selected_background)
                    except ValueError:
                        print(f"The background '{selected_background}' does not exist. Try again.")
                    else:
                        if self.scenemap.scene_bg:
                            self.scenemap.scene_bg[0] = {
                                'variant': bg_variant,
                                'pos': (0, 0)
                            }
                        else:
                            self.scenemap.scene_bg.append(
                                {
                                    'variant': bg_variant,
                                    'pos': (0, 0)
                                }
                            )
                        
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
                self.shift = False
            if event.key == pygame.K_LCTRL or event.key == pygame.K_RCTRL:
                self.ctrl = False

    def render(self, surf):
        surf.fill((255, 255, 255))
        self.scenemap.render(surf)
        if self.help_active:
            y:int = 0
            for shortcut in self.text_shortcuts:
                pos:tuple = (0, y)
                surf.blit(shortcut, pos)
                y += shortcut.get_height()
        else:
            surf.blit(draw_text('h - help'), (0, 0))
        surf.blit(self.current_asset_surf, self.mpos)
