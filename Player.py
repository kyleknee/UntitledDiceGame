from DiceRoster import DiceRoster

class Player:
    def __init__(self):
        self.score = 0
        self.total = 0
        self.availableStands = 3
        self.totalStands = 3
        self.availableBusts = 3
        self.totalBusts = 3
        self.busted = False
        self.gameOver = False
        self.dice_roster = DiceRoster(self, 510, 10, 130, 200, (1, 75, 7))
        self.money = 100
        # TODO: Create a class to manage game state (difficulty and current progression?)
        self.level = 1
        self.levels = {
            1: 200,
            2: 500,
            3: 1000,
            4: 3500,
            5: 8000,
            6: 20000,
            7: 35000, 
        }

    def get_dice_arr(self):
        self.dice_roster.update_dir_arr()
        return self.dice_roster.die_arr
        
    def update(self):
        return 

    def reset_totals(self):
        self.availableBusts = self.totalBusts
        self.availableStands = self.totalStands
        self.score = 0
        self.total = 0

        