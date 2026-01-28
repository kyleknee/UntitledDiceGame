import pygame
from Sprite import Sprite
from ui.Button import Button

class StickerToolTip:
    def __init__(self, x, y, object, type):
        self.x = x
        self.y = y
        self.object = object
        self.type = type # Buy or Sell whether you own an item or not
        self.background = Sprite("assets/ui/tt_background.png", self.x, self.y)
        self.buyButton = Button(self.x + self.background.image.get_width()/2 - 48, self.y + self.background.image.get_height() - 25, 85, 35, (255,255,255), "", (255,255,255), None, "assets/ui/tt_buy_b.png")
        self.closeButton = Button(self.x + self.background.image.get_width() - 32, self.y + 5, 85, 35, (255,255,255), "", (255,255,255), None, "assets/ui/tt_close_b.png")
        self.font = pygame.font.Font("./ui/VCR_OSD_MONO.ttf", 16)
        self.font_surface = self.font.render(self.object.name, False, (255,255,255))
        self.text_rect = self.font_surface.get_rect(center=(self.x + 45, self.y + 13))
        self.sellButton = Button(self.x + self.background.image.get_width()/2 - 48, self.y + self.background.image.get_height() - 25, 85, 35, (255,255,255), "", (255,255,255), None, "assets/ui/tt_sell_b.png")
        self.applyButton = Button(self.x + self.background.image.get_width()/2 + 8, self.y + self.background.image.get_height() - 25, 85, 35, (255,255,255), "", (255,255,255), None, "assets/ui/tt_apply_b.png")

    def draw(self, surface):
        surface.blit(self.background.image, (self.x, self.y))
        surface.blit(self.font_surface, self.text_rect)
        if self.type == "buy":
            surface.blit(self.buyButton.sprite.image, (self.buyButton.x, self.buyButton.y))
        elif self.type == "sell":
            surface.blit(self.sellButton.sprite.image, (self.sellButton.x, self.sellButton.y))
            surface.blit(self.applyButton.sprite.image, (self.applyButton.x, self.applyButton.y))
        surface.blit(self.closeButton.sprite.image, (self.closeButton.x, self.closeButton.y))