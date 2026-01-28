from ui.HUD import HUD
from ui.Button import Button
from ui.Text import Text
import pygame


class Interface:
    def __init__(self, game):
        self.game = game
        self.currencyText = Text(40, 305, 18, "Money", (255,255,255))
        self.currencyHUD = HUD(40, 326, 20, "$", (255,255,255), self.game.player.money)

        self.standsText = Text(8, 253, 16, "Stands", (255,255,255))
        self.standsHUD = HUD(28, 271, 20, "", (255,255,255), self.game.player.totalStands)

        self.bustsText = Text(73, 253, 16, "Busts", (255,255,255))
        self.bustsHUD = HUD(90, 271, 20, "", (255,255,255), self.game.player.totalBusts)

        self.scoreText = Text(45, 70, 16, "Score", (255,255,255))
        self.scoreHUD = HUD(63, 90, 16, "", (255,255,255), self.game.player.score)

        self.totalText = Text(45, 115, 16, "Total", (255,255,255))
        self.totalHUD = HUD(63, 134, 16, "", (255,255,255), self.game.player.total)

        self.goalHUD = HUD(53, 22, 20, "", (255,255,255), self.game.player.levels[self.game.player.level])

        self.playButton = Button(525, 300, 85, 35, (255,255,255), "Play", (255,255,255), None, "assets/ui/button_2.png")
        self.playButton.set_font_size(24)

    def draw(self, surface):
        self.currencyText.draw(surface)
        self.currencyHUD.draw(surface)
        self.standsText.draw(surface)
        self.standsHUD.draw(surface)
        self.bustsText.draw(surface)
        self.bustsHUD.draw(surface)
        self.scoreText.draw(surface)
        self.scoreHUD.draw(surface)
        self.totalText.draw(surface)
        self.totalHUD.draw(surface)
        self.goalHUD.draw(surface)
        self.playButton.draw(surface)

    def update(self):
        self.currencyHUD.update(self.game.player.money)
        self.standsHUD.update(self.game.player.totalStands)
        self.bustsHUD.update(self.game.player.totalBusts)
        self.goalHUD.update(self.game.player.levels[self.game.player.level])
        