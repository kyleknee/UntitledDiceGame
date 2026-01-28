from ui.HUD import HUD
from ui.Button import Button


class Interface:
    def __init__(self, game):
        self.game = game
        # Buttons
        self.rollButton = Button(self.game.vwidth - 220, self.game.vheight - 60, 95, 40, (125,125,125), "Roll", (255,255,255), "Roll")
        self.standButton = Button(self.game.vwidth - 110, self.game.vheight - 60, 95, 40, (125,125,125), "Stand", (255,255,255))

        # HUDs
        self.scoreHUD = HUD(66, 98, 18, "", (255,255,255), self.game.player.score)
        self.totalHUD = HUD(66, 142, 18, "", (255,255,255), self.game.player.total)
        self.goalHUD = HUD(66, 37, 18, "", (255,255,255), self.game.player.levels.get(self.game.player.level))
        self.rollsHUD = HUD(30, 257, 18, "", (255,255,255), self.game.player.availableStands)
        self.bustsHUD = HUD(91, 257, 18, "", (255,255,255), self.game.player.availableBusts)
        self.moneyHUD = HUD(66, 321, 18, "$", (255,255,255), self.game.player.money)
        self.bustedHUD = HUD(self.game.vwidth/2 - 128, self.game.vheight/2, 64, "BUSTED", (255,0,0))
        self.gameoverHUD = HUD(self.game.vwidth/2 - 128, self.game.vheight/2, 64, "GAME OVER", (255,0,0))
        self.successHUD = HUD(self.game.vwidth/2 - 128, self.game.vheight/2, 64, "SUCCESS!!", (0,0,0))
        self.pending_score = 0
        self.pendingScoreHUD = HUD(170, 290, 18, "", (0,0,0), self.pending_score)


    def draw(self, surface):
        self.rollButton.draw(surface)
        self.standButton.draw(surface)
        self.scoreHUD.draw(surface, "center")
        self.totalHUD.draw(surface, "center")
        self.rollsHUD.draw(surface)
        self.bustsHUD.draw(surface)
        self.goalHUD.draw(surface, "center")
        self.moneyHUD.draw(surface, "center")
        if self.game.player.gameOver:
            self.gameoverHUD.draw(surface)
        if self.game.player.busted:
            self.bustedHUD.draw(surface)
        if self.game.player.total >= self.game.player.levels.get(self.game.player.level):
            self.successHUD.draw(surface)
        if self.pending_score > 0:
            self.pendingScoreHUD.draw(surface)

    def update(self):
        self.scoreHUD.update(self.game.player.score)
        self.totalHUD.update(self.game.player.total)
        self.rollsHUD.update(self.game.player.availableStands)
        self.bustsHUD.update(self.game.player.availableBusts)
        self.goalHUD.update(self.game.player.levels.get(self.game.player.level))
        self.moneyHUD.update(self.game.player.money)
        # Maybe add other buttons
        self.rollButton.update()
        self.pendingScoreHUD.update(self.pending_score)
        