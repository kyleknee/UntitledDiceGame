from Sprite import Sprite
import random

class GreenD10:
    def __init__(self, x, y, player):
        self.x = x
        self.y = y
        self.player = player
        self.sprite = Sprite("assets/dice_sprites/non_playable/gd10.png", 0, 0)
        self.inventory_sprite = Sprite("assets/dice_sprites/non_playable/gd10_inv.png", 0, 0)
        self.value = 10
        self.width = 84
        self.height = 84
        self.name = "Green D10"
        self.type = "on keep"

    def draw(self, surface):
        surface.blit(self.sprite.image, (self.x, self.y))

    def effect(self):
        self.player.score += random.choice([100,200,300,400,500,600,700,800,900,100])