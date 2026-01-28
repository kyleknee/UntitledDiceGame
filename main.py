from GameEngine import GameEngine

game = GameEngine(1280, 720, "Dice Game")

while not game.exit:
    game.run()
    game.clock.tick(game.frameRate)