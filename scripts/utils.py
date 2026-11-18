import pygame, os, json

pygame.init()

# Annotate constants
SCREEN_SIZE: tuple
DISPLAY_SIZE : tuple
SCREEN_CENTER: tuple
DISPLAY_CENTER: tuple
FONT: pygame.Font
BASE_IMG_PATH: str
BASE_SCENE_MAP_PATH: str
BASE_JSON_PATH: str
DIALOGUE_BOX_SIZE: tuple
DIALOGUE_BOX_POS: tuple
CHARACTER_TALKING_POS:tuple = (650, 100)
INTERACTABLE_ASSET_TYPES: set

# Initialize constants
SCREEN_SIZE = (1000, 750)
DISPLAY_SIZE = (1000, 750)
DISPLAY_CENTER = (DISPLAY_SIZE[0] / 2, DISPLAY_SIZE[1] / 2)
SCREEN_CENTER = (SCREEN_SIZE[0] / 2, SCREEN_SIZE[1] / 2)
FONT = pygame.font.SysFont('consolas', 20)
BASE_IMG_PATH= 'assets/images/'
BASE_SCENE_MAP_PATH = 'assets/scenes/'
BASE_JSON_PATH = 'assets/dialogue/'
TEXT_BOX_POS = (0, 600)
TEXT_BOX_SIZE = (SCREEN_SIZE[0], 200)
INTERACTABLE_ASSET_TYPES = {'characters_far', 'evidence_far', 'bg_interactables'}

def load_image(path:str, colorkey:tuple=(1, 1, 1)):
    '''
    Docstring for load_image
    
    :param path: name of the image file or path to the image file. Must include image file name
    :param colorkey: RGB value to set as transparent
    
    Loads a single image file and converts it into a pygame.Surface object

    Returns -> a pygame.Surface object
    '''
    img = pygame.image.load(BASE_IMG_PATH + path).convert_alpha()
    img.set_colorkey(colorkey)
    return img

def load_images(path:str, colorkey:tuple = (1, 1, 1)):
    '''
    Docstring for load_images
    
    :param path: name of the folder or path to the folder containing the image files
    :param colorkey: RGB value to set as transparent

    Takes a folder containing multiple image files and converts them into pygame.Surface objects
    - Format for the image files inside of the folder must be: 00.png 01.png 02.png
    - Useful for animation frames

    Returns -> a list containing the pygame.Surface objects
    '''
    images = []
    for img_name in sorted(os.listdir(BASE_IMG_PATH + path)):
        images.append(load_image(path + '/' + img_name, colorkey))
    return images

def load_json(path:str) -> dict:
        f = open(BASE_JSON_PATH + path, 'r')
        data: dict = json.load(f)
        f.close()
        
        return data

def get_file_names(path:str, seperator:str=None) -> list:
    filenames = []
    for file in sorted(os.listdir(path)):
        filename:str = file.split('.')[0]
        if seperator == None:
             filenames.append(filename)
        else:
            filenames.append(filename.split(seperator)[0])
    return filenames

def create_text_surf(text:str, text_color:tuple) -> pygame.Surface:
    return FONT.render(text, False, text_color)