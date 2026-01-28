import pygame

class Sprite(pygame.sprite.Sprite):
    def __init__(self, image_path, x, y):
        super().__init__()
        self.image = pygame.image.load(image_path).convert_alpha()  # Load image
        self.rect = self.image.get_rect(topleft=(x, y))  # Create a rect for positioning
        self.width, self.height = self.image.get_size()

    def click_in_bounds(self, mouse_x, mouse_y, slot_x, slot_y):
        return (slot_x <= mouse_x <= slot_x + self.width and slot_y <= mouse_y <= slot_y + self.height)


    