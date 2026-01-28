import pygame
from Sprite import Sprite

class KeepZone:
    def __init__(self, x, y, width, height, color):
        self.x = x
        self.y = y 
        self.width = width 
        self.height = height 
        self.color = color # (R,G,B) Color
        self.background = Sprite("assets/backdrop.png", 0, 0)
        self.sprite = Sprite("assets/keepzone.png", 0, 0)
        self.polygon = [(0, 330), (145,240), (925,685), (885,720), (0,720)]

    def draw(self, surface):
        # Draw background
        surface.blit(self.background.image, (0, 0)) # TODO: separate backgound and UI into different sprites
        # keep zone shouldn't handle drawing background or UI
        # This should go in PlayInterface
        

    def on_click(self):
        return
    
    def die_in_bounds(self, x, y):
        #return (self.x <= x <= self.x + self.width and self.y <= y <= self.y + self.height)
        return self.point_in_polygon(x, y)
    
    def point_in_polygon(self, x, y):
        """
        Determine if a point (x, y) is inside a polygon.

        Args:
            x, y: Coordinates of the point to test.
            polygon: List of (x, y) tuples representing the polygon vertices.

        Returns:
            True if the point is inside the polygon, False otherwise.
        """
        num_vertices = len(self.polygon)
        inside = False

        j = num_vertices - 1  # index of the last vertex
        for i in range(num_vertices):
            xi, yi = self.polygon[i]
            xj, yj = self.polygon[j]

            # Check if point is within the vertical bounds of the edge
            intersects = ((yi > y) != (yj > y)) and \
                        (x < (xj - xi) * (y - yi) / (yj - yi + 1e-12) + xi)
            if intersects:
                inside = not inside

            j = i

        return inside
    
    def has_busted(self, die_arr):

        # Check for a 1, 5, or triple
        counts = {}
        for die in die_arr:
            if die.value == 1 or die.value == 5:
                return False
            counts[die.value] = counts.get(die.value, 0) + 1
            if counts[die.value] >= 3: # Check it has atleast a triple
                return False
        return True
    
    def evaluate_roll(self, die_arr):
        
        # Evaluates Roll
        # Returns score or 0 if roll is invalid

        score_arr = []
        count_arr = []
        count = 0
            
        for die in die_arr: #start looping through dice to evaluate
            for die2 in die_arr: #check the die value against all values in the keep
                if die.value == die2.value:
                    count += 1
            score_arr.append(die.value)
            count_arr.append(count)
            count = 0

        roll_score = self.calculate_roll(score_arr, count_arr)
        if roll_score == 0: #Returns 0 on Bad Keep
            return 0 
        mult, flat_score = self.calculate_mult(die_arr)   

        return roll_score * mult + flat_score
        
    def calculate_roll(self, score_arr, count_arr):

        score = 0
        already_scored = []
        straight_check = []

        for v in score_arr:
            straight_check.append(v)

        straight_check.sort()
        if straight_check == [1, 2, 3, 4, 5, 6]:
            return 5000 
        
        for i in range(len(score_arr)):
            if (score_arr[i] in already_scored) and count_arr[i] >= 3: #check if a triple has already been scored
                continue
            if score_arr[i] == 1 and count_arr[i] < 3: #check if a single 1 is scored
                score += 100
            elif score_arr[i] == 5 and count_arr[i] < 3: #check if a single 5 is scored
                score += 50
            elif (score_arr[i] == 2 or 3 or 4 or 6) and count_arr[i] < 3: #check for a bad keep
                return 0
            elif count_arr[i] >= 3: #check for triples
                if score_arr[i] == 1:
                    score += 1000 * (count_arr[i] - 2)
                else:
                    score += score_arr[i] * 100 * (count_arr[i] - 2)
            already_scored.append(score_arr[i])

        return score
    
    def calculate_mult(self, scored_die):
        # Calculate number and multiplier from color'd dice
        counts = {}
        for die in scored_die:
            if counts.get(die.face_color) is None:
                counts[die.face_color] = [die.value]
            else:
                 counts[die.face_color].append(die.value)

        mult = 1
        flat_score = 0
        for key in counts:
            if counts.get(key) is not None and key == (255,0,0):
                for val in counts.get(key):
                    if val == 1:
                        mult = mult * 10
                    else:
                        mult = mult * val
            elif counts.get(key) is not None and key == (255,255,0):
                for val in counts.get(key):
                    if val == 1:
                        mult += 10
                    else:
                        mult += val
            elif counts.get(key) is not None and key == (0,255,0):
                for val in counts.get(key):
                    flat_score += 200
                
        return mult, flat_score

 
    



# zone = KeepZone(1, 1, 1, 1, (0,0,0))
# dieA = Die(50, 100, 2, "dieA")
# dieB = Die(100, 100, 2, "dieB")
# dieC = Die(150, 100, 2, "dieC")
# dieD = Die(100, 100, 1, "dieD")
# dieE = Die(150, 100, 5, "dieE")
# dieF = Die(150, 100, 5, "dieF")

# print(zone.evaluate_roll([dieA, dieB, dieC, dieD, dieE, dieF]))

# counts = {(255, 0, 0): [4, 4, 4, 5], (255, 255, 0): [4]}



# OLD KEEP FUNCTION FROM SCENE_PLAY
# def keep(self):
#         scored_die = [] # to be scored dice
#         for die in self.die_arr:
#             if self.keepZone.die_in_bounds(die.x, die.y) and die.scored is False:
#                 scored_die.append(die)
#             elif die.scored is False:
#                 die.active = False
#         # Check if valid roll
#         evaluation = self.keepZone.evaluate_roll(scored_die)
#         if evaluation is None:
#             raise TypeError("Returning None in evaluation, check edge case!")
#         elif evaluation == 0:
#             # raise TypeError("Bad Roll, handle accordingly....")
#             print("Bad Action: KEEP")
#             self.step_back()
#             return
#         else:
#             self.game.player.score += evaluation
#             for die in scored_die:
#                 die.scored = True
#         self.interface.rollButton.state = "Roll"