import pygame
from ui.MenuInterface import Interface


class SceneMenu:
    def __init__(self, game, screen, surface, player):
        self.name = "menu"
        self.currentFrame = 0
        self.game = game
        self.screen = screen
        self.surface = surface
        self.player = player
        self.interface = Interface(self.player)
        self.window_w = self.game.vwidth
        self.window_h = self.game.vheight

    def on_end(self):
        # DO SOMETHING
        return

    def render(self):
        return
    
    def render(self):
        self.surface.fill((3, 82, 11))

        # Draw Interface
        self.interface.draw(self.surface)
        

        # Scale the virtual surface to fit the window
        window_width, window_height = self.screen.get_size()
        scaled_surface = self.game.game.transform.scale(self.surface, (window_width, window_height))
        self.window_w = scaled_surface.get_width()
        self.window_h = scaled_surface.get_height()

        # Draw virtual surface to screen
        self.screen.blit(scaled_surface, (0, 0))
        self.game.game.display.update()  # Update Screen
    
    def handle_event(self, e):
        mouse_x, mouse_y = pygame.mouse.get_pos()
        scaled_x = mouse_x * self.game.vwidth / self.window_w
        scaled_y = mouse_y * self.game.vheight / self.window_h

        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            if self.interface.playButton.click_in_bounds(scaled_x, scaled_y):
                self.game.change_scene(2)

        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            if self.interface.quitButton.click_in_bounds(scaled_x, scaled_y):
                self.game.exit = True

        # invevntory button on main menu for testing
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            if self.interface.invenButton.click_in_bounds(scaled_x, scaled_y):
                self.game.change_scene(1)                     

        return

    def update(self):
        self.render()
        self.interface.update()
        return
    


