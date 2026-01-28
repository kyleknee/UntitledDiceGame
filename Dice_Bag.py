import pygame

class BagSlot:
    def __init__(self, x, y, width, height, color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self.object = None

    def draw(self, surface):
        if self.object is not None:
            pygame.draw.rect(surface, (90, 90, 90), (self.x, self.y, self.width, self.height))
            #TODO: Fix inventory sprites so they are no longer 50x50
            surface.blit(pygame.transform.scale_by(self.object.inventory_sprite.image, 0.64), (self.x, self.y))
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

        


class DiceBag:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.brown = (215, 0, 0)
        self.slots = [BagSlot(self.x + 9, self.y + 4, 32, 32, (100, 100, 100)),
                      BagSlot(self.x + 52, self.y + 4, 32, 32, (100, 100, 100)),
                      BagSlot(self.x + 93, self.y + 4, 32, 32, (100, 100, 100)),
                      BagSlot(self.x + 9, self.y + 39, 32, 32, (100, 100, 100)),
                      BagSlot(self.x + 52, self.y + 39, 32, 32, (100, 100, 100)),
                      BagSlot(self.x + 93, self.y + 39, 32, 32, (100, 100, 100)),]

    def draw(self, surface):
        for slot in self.slots:
            slot.draw(surface)

    def reset(self):
        for slot in self.slots:
            slot.object = None

    