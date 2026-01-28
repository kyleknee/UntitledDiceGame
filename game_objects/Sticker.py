from Sprite import Sprite

class Sticker:

    def __init__(self, x, y, value, color):
        self.x = x
        self.y = y
        self.value = value
        self.color = color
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
        self.name = f"{self.color_codes[color]}Sticker{self.value}"
        self.sprite = Sprite(f"assets/sticker_sprites/{self.color_codes[color]}sticker{self.value}.png", self.x, self.y)
        self.inventory_sprite = Sprite(f"assets/sticker_sprites/sticker_inv_sprites/{self.color_codes[color]}stickerinv{self.value}.png", self.x, self.y)

    def draw(self, surface):
        surface.blit(self.sprite.image, (self.x, self.y))

    