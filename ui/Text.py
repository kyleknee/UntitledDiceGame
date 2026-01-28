import pygame

class Text:
    def __init__(self, x, y, font_size, text, color):
        self.x = x
        self.y = y 
        self.font_size = font_size
        self.text = text
        self.color = color
        self.font = pygame.font.Font("./ui/VCR_OSD_MONO.ttf", self.font_size)
        self.font_surface = self.font.render(f"{self.text}", False, self.color)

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