from Sprite import Sprite

class Chip:
    def __init__(self, x, y, type):
        self.x = x
        self.y = y
        self.type = type
        self.width = 64
        self.height = 64
        self.color_codes = {
            (255,255,255): "w",
            (255,0,0): "r",
            (0,255,0): "g",
            (255,255,0): "y"
        }
        self.offset_x = 0
        self.offset_y = 0
        
        if self.type == "stand":
            self.sprite = Sprite("assets/chips/standchip.png", 0, 0)
            self.inventory_sprite = Sprite("assets/chips/standchip_inv.png", 0, 0)
            self.name = "Stand Chip"
        else:
            self.sprite = Sprite("assets/chips/bustchip.png", 0, 0)
            self.inventory_sprite = Sprite("assets/chips/bustchip_inv.png", 0, 0)
            self.name = "Bust Chip"

    def draw(self, surface):
        surface.blit(self.sprite.image, (self.x, self.y))