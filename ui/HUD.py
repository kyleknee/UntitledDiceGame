import pygame

class HUD:
    def __init__(self, x, y, font_size, text, color, value=None):
        self.x = x
        self.y = y 
        self.font_size = font_size
        self.value = value
        self.text = text
        self.color = color
        self.font = pygame.font.Font("./ui/VCR_OSD_MONO.ttf", self.font_size)
        if value is None:
            self.font_surface = self.font.render(f"{self.text}", False, self.color)
        else:
            self.font_surface = self.font.render(f"{self.text}{self.value}", False, self.color)

    def draw(self, surface, pos="topleft"):
        # pos is either center, topleft, or topright depending on where we want the text drawn from
        # choose topleft by default / without argument

        if pos == "center":
            # Get text rect and center it on the button
            text_rect = self.font_surface.get_rect(center=(self.x, self.y))
            surface.blit(self.font_surface, text_rect)
        elif pos == "right":
            # Get text rect and center it on the button
            text_rect = self.font_surface.get_rect(topright=(self.x, self.y))
            surface.blit(self.font_surface, text_rect)
        else:
            # Get text rect and center it on the button
            text_rect = self.font_surface.get_rect(topleft=(self.x, self.y))
            surface.blit(self.font_surface, text_rect)

    def update(self, value):
        self.font_surface = self.font.render(f"{self.text}{value}", False, self.color)
