import pygame
from Sprite import Sprite

class Button:
    def __init__(self, x, y, width, height, color, text, text_color, state=None, sprite_path=None):
        self.x = x
        self.y = y 
        self.width = width 
        self.height = height 
        self.color = color # (R,G,B) Color
        self.disabled_color = (205, 205, 205)
        self.text = text # String to display on button
        self.text_color = text_color
        self.fontSize = 32
        self.font = pygame.font.Font("./ui/VCR_OSD_MONO.ttf", self.fontSize)
        self.font_surface = self.font.render(self.text, False, self.text_color)
        self.enabled = True
        self.state = state
        if sprite_path:
            self.sprite = Sprite(sprite_path, x, y)
        else:
            self.sprite = sprite_path

    def draw(self, surface):

        if self.sprite:
            surface.blit(self.sprite.image, (self.x, self.y))
            # Get text rect and center it on the button
            text_rect = self.font_surface.get_rect(center=(self.x + self.width // 2,
                                                        self.y + self.height // 2))
            surface.blit(self.font_surface, text_rect)
        else:
            if self.enabled:
                # Draw background
                pygame.draw.rect(surface, self.color, (self.x, self.y, self.width, self.height))
            else:
                pygame.draw.rect(surface, self.disabled_color, (self.x, self.y, self.width, self.height))
            
            # Get text rect and center it on the button
            text_rect = self.font_surface.get_rect(center=(self.x + self.width // 2,
                                                        self.y + self.height // 2))
            surface.blit(self.font_surface, text_rect)

    def on_click(self):
        return
    
    def set_font_size(self, size):
        self.font = pygame.font.Font("./ui/VCR_OSD_MONO.ttf", size)
        self.font_surface = self.font.render(self.text, False, self.text_color)
    
    def update(self):
        self.font = pygame.font.Font("./ui/VCR_OSD_MONO.ttf", self.fontSize)

        if self.state is None:
            self.font_surface = self.font.render(f"{self.text}", False, self.text_color)
        else:
            self.font_surface = self.font.render(f"{self.state}", False, self.text_color)
    
    def click_in_bounds(self, x, y):
        return (self.x <= x <= self.x + self.width and self.y <= y <= self.y + self.height)
    
    

        