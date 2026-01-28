import pygame
from game_objects.Die import Die

class RosterSlot:
    def __init__(self, x, y, width, height, color, object=None):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self.object = object

    def draw(self, surface):
        if self.object is not None:
            pygame.draw.rect(surface, (90, 90, 90), (self.x, self.y, self.width, self.height))
            surface.blit(self.object.inventory_sprite.image, (self.x, self.y))
        else:
            pygame.draw.rect(surface, self.color, (self.x, self.y, self.width, self.height))

    def click_in_bounds(self, x, y):
        return (self.x <= x <= self.x + self.width and self.y <= y <= self.y + self.height)
    
    def collision(self, x, y, width, height):
        return (
            self.x < x + width and
            self.x + self.width > x and
            self.y < y + height and
            self.y + self.height > y
        )

class DiceRoster:
    def __init__(self, player, x, y, width, height, color):
        self.player = player
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self.dieA = Die(520, 15, "dieA")
        self.dieB = Die(520, 75, "dieB")
        self.dieC = Die(520, 135, "dieC")
        self.dieD = Die(580, 15, "dieD")
        self.dieE = Die(580, 75, "dieE")
        self.dieF = Die(580, 135, "dieF")
        self.die_arr = [self.dieA, self.dieB, self.dieC, 
                        self.dieD, self.dieE, self.dieF]
        self.slots = [
            RosterSlot(520, 15, 50, 50, (100,100,100), self.dieA),
            RosterSlot(520, 75, 50, 50, (100,100,100), self.dieB),
            RosterSlot(520, 135, 50, 50, (100,100,100), self.dieC),
            RosterSlot(580, 15, 50, 50, (100,100,100), self.dieD),
            RosterSlot(580, 75, 50, 50, (100,100,100), self.dieE),
            RosterSlot(580, 135, 50, 50, (100,100,100), self.dieF),
        ]

    def draw(self, surface):
        for slot in self.slots:
            slot.draw(surface)
        
    def update_dir_arr(self):
        self.die_arr = []
        for slot in self.slots:
            if slot.object:
                self.die_arr.append(slot.object)
    
    def get_roster(self):
        return self.player.die_arr