from ui.Button import Button

class Interface:
    def __init__(self, game):
        self.game = game

        self.playButton = Button(265, 120, 110, 50, (255,255,255), "Play", (0,0,0), "Play")
        self.settingsButton = Button(265, 180, 110, 50, (255, 255, 255), "Settings", (0 , 0, 0), "Settings")
        self.settingsButton.fontSize = 20
        self.quitButton = Button(265, 240, 110, 50, (255, 255, 255), "Quit", (0 , 0, 0), "Quit")
        # invevntory button on main menu for testing
        self.invenButton = Button(265, 300, 110, 50, (255, 255, 255), "Inventory", (0 , 0, 0), "Inventory")
        self.invenButton.fontSize = 20

        return

    def draw(self, surface):
        self.playButton.draw(surface)
        self.settingsButton.draw(surface)
        self.quitButton.draw(surface)
        self.invenButton.draw(surface)
        return

    def update(self):
        self.playButton.update()
        self.settingsButton.update()
        self.quitButton.update()
        self.invenButton.update()
        return