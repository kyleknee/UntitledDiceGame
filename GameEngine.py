import pygame
from scenes.Scene_Menu import SceneMenu
from scenes.Scene_Play import ScenePlay
from scenes.Scene_Shop import SceneShop
from Player import Player
from Dice_Bag import DiceBag

VIRTUAL_WIDTH, VIRTUAL_HEIGHT = 640, 360

#TODO: Anywhere text is drawn via a sprite, fix it so that its drawn with pygame (Especially on Buttons)
#TODO: Button Class - it has too many properties, we will probably need to create different types of buttons i.e. (button vs sprite_button)
#TODO: UI Elements are a bit of a mess, find some time to tidy them up and make all the uses consistent
#TODO: Add a text UI element (class) so we're not using a full HUD for everything
#TODO: DiceViewer checks hard coded polygons for determining which face is clicked, consider adding something to Spirte class
#      that can handle this instead. i.e. bounding box which ignores any transparant pixels in the sprite (or just add a Bbox attribute to the class)
#TODO: A lot of repeat code in dice rotation logic, consider a refactor
#TODO: Fix bug that makes items bought from store not offset properly when selected

class GameEngine:
    def __init__(self, width, height, title):
        self.width = width
        self.height = height
        self.game = pygame
        self.game.init()
        self.game.font.init()
        self.game.display.set_caption(title)
        # Main window for drawing surfaces too
        self.screen = self.game.display.set_mode((width, height), self.game.RESIZABLE)
        # Surface that represents the game to be scaled to window size
        self.surface = self.game.Surface((VIRTUAL_WIDTH, VIRTUAL_HEIGHT))
        self.title = title
        self.exit = False
        self.frameRate = 60
        self.currentFrame = 0
        self.vwidth = VIRTUAL_WIDTH
        self.vheight = VIRTUAL_HEIGHT
        self.clock = pygame.time.Clock()
        self.player = Player()
        self.dice_bag = DiceBag(0, 173)
        self.sceneMap = [SceneMenu(self, self.screen, self.surface, self.player), SceneShop(self, self.screen, self.surface, self.player, self.dice_bag), ScenePlay(self, self.screen, self.surface, self.dice_bag)]
        self.currentScene = self.sceneMap[0]

    def current_scene(self):
        return self.currentScene

    def change_scene(self, scene):
        self.currentScene = self.sceneMap[scene]

    def get_scene(self, scene):
        return self.sceneMap[scene]

    def game(self):
        return self.game
    
    def reset_game(self):
        self.player = Player()
        self.sceneMap[1] = SceneShop(self, self.screen, self.surface, self.player, self.dice_bag)
        self.sceneMap[2] = ScenePlay(self, self.screen, self.surface, self.dice_bag)

    def run(self):
        self.currentFrame += 1
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                self.exit = True
            elif e.type == pygame.VIDEORESIZE:
                # Update window size when user resizes
                self.screen = pygame.display.set_mode((e.w, e.h), pygame.RESIZABLE)
            
            self.currentScene.handle_event(e)

        self.currentScene.update()



