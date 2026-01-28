import pygame
import random
import math
from game_objects.Die import Die
from Player import Player
from KeepZone import KeepZone
from ui.PlayInterface import Interface

class ScenePlay:
    def __init__(self, game, screen, surface, dice_bag):
        self.game = game
        self.screen = screen
        self.surface = surface
        self.dice_bag = dice_bag
        self.die_arr = self.game.player.get_dice_arr()
        self.kept_die = []
        self.pending_die = []
        self.window_w = self.game.vwidth
        self.window_h = self.game.vheight
        self.interface = Interface(game)
        self.keepZone = KeepZone(0, 250, 500, 110, (191, 67, 71))
        self.keep_slots = [(164,310),(204,310),(244,310),
                           (284,310),(324,310),(364,310)]
    
    def load_scene(self):
        self.die_arr = self.game.player.get_dice_arr()
        self.game.player.reset_totals()

    def on_end(self):
        # DO SOMETHING
        return

    def do_action(self):
        # DO SOMETHING
        return

    def render(self):
        self.surface.fill((3, 82, 11))  # Clear screen every frame


        self.keepZone.draw(self.surface)

        for die in self.game.player.get_dice_arr():
            if die.active:
                die.draw(self.surface)

        for i in range(0, len(self.kept_die)):
            self.kept_die[i].draw_inv(self.surface, self.keep_slots[i])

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
            
            for die in self.die_arr: # Pick up die on mouse down
                if die.click_in_bounds(scaled_x, scaled_y):
                    print(die.scored, die.active)
                    die.dragging = True
                    die.offset_x = die.x - scaled_x
                    die.offset_y = die.y - scaled_y

            if self.interface.rollButton.click_in_bounds(scaled_x, scaled_y) and self.interface.rollButton.enabled: # Roll Dice
                if self.interface.rollButton.state == "Roll":
                    self.roll()
                elif self.interface.rollButton.state == "Keep":
                    self.keep()
                    self.calculate_pending()

            if self.interface.standButton.click_in_bounds(scaled_x, scaled_y):
                self.stand()
                self.calculate_pending()
                    
        elif e.type == pygame.MOUSEBUTTONUP and e.button == 1: # Release die on mouse up
            for die in self.die_arr:
                die.dragging = False

        elif e.type == pygame.MOUSEMOTION: # Offset drag of dice so it doesnt snap to mouse
            for die in self.die_arr:
                if die.dragging:
                    die.x = scaled_x + die.offset_x
                    die.y = scaled_y + die.offset_y

        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 3:
            for die in self.die_arr: # Select die to move to keep zone
                if die.click_in_bounds(scaled_x, scaled_y):
                    die.active = False
                    self.kept_die.append(self.die_arr.pop(self.die_arr.index(die)))
                    self.calculate_pending()  

            for die in self.kept_die: # Select die in keep zone to return to play
                slot_x, slot_y = self.keep_slots[self.kept_die.index(die)]
                if die.inventory_sprite.click_in_bounds(scaled_x, scaled_y, slot_x, slot_y) and die.scored == False:
                    die.active = True
                    self.die_arr.append(self.kept_die.pop(self.kept_die.index(die)))
                    self.calculate_pending()
    
    def calculate_pending(self):
        # Checking non scored die in keepzone for the possible score if kept
        for die in self.kept_die:
            if not die.scored:
                self.pending_die.append(die)

        self.interface.pending_score = (self.keepZone.evaluate_roll(self.pending_die))
        self.pending_die = [] 

    def roll(self):
        dice_rolled = []
        # Generate new dice values
        for die in self.die_arr:
            if not die.active and not die.scored:
                die.active = True
                die.roll()
                dice_rolled.append(die)

                die.reposition(self.die_arr)

        # Update roll button state and disable
        self.interface.rollButton.enabled = False
        self.interface.rollButton.state = "Keep"

        # Check for bust
        if self.keepZone.has_busted(dice_rolled):
            self.game.player.busted = True

    def keep(self):
        scored_die = [] # to be scored dice
        for die in self.kept_die:
            if die.scored is False:
                scored_die.append(die)
        # Check if valid roll
        evaluation = self.keepZone.evaluate_roll(scored_die)
        if evaluation is None:
            raise TypeError("Returning None in evaluation, check edge case!")
        elif evaluation == 0:
            # raise TypeError("Bad Roll, handle accordingly....")
            print("Bad Action: KEEP")
            self.step_back()
            return
        else:
            self.game.player.score += evaluation
            # Trigger on Keep Effects after evaluating roll
            self.trigger_on_keep_effects()
            for die in scored_die:
                die.scored = True
        self.interface.rollButton.state = "Roll"

        #Reset all non kept dice
        for die in self.die_arr:
            die.active = False

    def stand(self):
        self.game.player.total += self.game.player.score
        self.game.player.score = 0
        self.game.player.availableStands -= 1
        self.reset_play()

    # Look into a good way to keep track of time  THIS MIGHT GET AXED
    def re_roll(self):
        # Checks to see if all dice are score
        if len(self.kept_die) == 6:
            for die in self.kept_die:
                if die.scored is False:
                    return
            # Waits then resets the position and state of all dice
            pygame.time.delay(600)
            self.reset_play()

    def reset_play(self):
        for die in self.kept_die:
            self.die_arr.append(die)
        self.kept_die = []
        for die in self.die_arr:
            die.scored = False
            die.active = False
            die.x = die.initial_position[0]
            die.y = die.initial_position[1]
        self.interface.rollButton.enabled = True
        self.interface.rollButton.state = "Roll"
        self.game.player.busted = False

    def ready_to_keep(self):
        # Re-enables keep button when a dice enters the keep zone
        state = self.interface.rollButton.state
        for die in self.kept_die:
            if die.scored:
                continue
            elif not die.scored and state == "Keep":
                self.interface.rollButton.enabled = True
                return
        if state == "Keep":
            self.interface.rollButton.enabled = False

    def bust(self):
        if not self.game.player.busted:
            return
        
        self.game.player.availableBusts -= 1
        if self.game.player.availableBusts <= 0:
            self.lose()
            

        self.reset_play()
        self.game.player.score = 0
        pygame.time.delay(1500)
    
    def step_back(self):
        to_remove = []
        for die in self.kept_die:
            if not die.scored:
                to_remove.append(die)
        for die in to_remove:
            self.kept_die.remove(die)
            self.die_arr.append(die)
            die.active = True
                
        self.interface.rollButton.enabled = False
        self.interface.rollButton.state = "Keep"

    def win(self):
        self.game.player.level += 1
        pygame.time.delay(2500)
        self.game.sceneMap[1].load_scene()
        self.game.change_scene(1)

    def lose(self):
        pygame.time.delay(2500)
        self.game.reset_game()
        self.game.change_scene(0)
    
    def trigger_on_roll_effects(self):
        return
    
    def trigger_on_keep_effects(self):
        for slot in self.dice_bag.slots:
            if hasattr(slot.object, 'type'):
                if slot.object.type == "on keep":
                    slot.object.effect()
    
    def trigger_end_of_round_effects(self):
        return

    def update(self):
        self.render()
        self.re_roll()
        self.ready_to_keep()
        self.interface.update()
        if self.game.player.busted:
            self.bust()
        if self.game.player.total >= self.game.player.levels.get(self.game.player.level):
            self.interface.update() # Call update and render one last time to update before win screen
            self.render()
            self.win()
            return
        if self.game.player.availableStands <= 0 or self.game.player.availableBusts <= 0:
            self.game.player.gameOver = True
            self.interface.update() # Call update and render one last time to update before lose screen
            self.render()
            self.lose()
            return

        
