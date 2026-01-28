import pygame

class ShopItem:

    def __init__(self, x, y, object, cost):
        self.x = x
        self.y = y
        self.object = object
        self.width = object.width
        self.height = object.height
        self.cost = cost
        self.font = pygame.font.Font("./ui/VCR_OSD_MONO.ttf", 16)
        self.font_surface = self.font.render(f"${self.cost}", False, (0,0,0))

    def draw(self, surface):
        self.object.x = self.x
        self.object.y = self.y
        self.object.draw(surface)

        # Get text rect and center it on the button, and display below
        text_rect = self.font_surface.get_rect(center=(self.x + self.object.width // 2,
                                                    self.y + self.object.height + 10))
        surface.blit(self.font_surface, text_rect)

    def click_in_bounds(self, x, y):
        return (self.x <= x <= self.x + self.width and self.y <= y <= self.y + self.height)

    def buy(self, dice_bag, player):
        for slot in dice_bag.slots:
            if slot.object is None and player.money >= self.cost:
                player.money -= self.cost
                slot.object = self.object
                slot.object.x = slot.x
                slot.object.y = slot.y
                return
        