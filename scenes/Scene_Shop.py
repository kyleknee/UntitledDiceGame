import pygame
import random
import math
from game_objects.Die import Die
from game_objects.Chip import Chip
from game_objects.Sticker import Sticker
from game_objects.GreenD10 import GreenD10
from Dice_Bag import DiceBag
from DiceViewer import DiceViewer
from ui.ShopInterface import Interface
from ui.Button import Button
from ui.DiceToolTip import DiceToolTip
from ui.StickerToolTip import StickerToolTip
from ui.ChipToolTip import ChipToolTip
from ui.NonPlayableToolTip import NonPlayableToolTip
from game_objects.Shop_Item import ShopItem
from Sprite import Sprite


class SceneShop:
    def __init__(self, game, screen, surface, player, dice_bag):
        self.game = game
        self.screen = screen
        self.surface = surface
        self.player = player
        self.scored_die_arr = []
        self.window_w = self.game.vwidth
        self.window_h = self.game.vheight
        self.player = player
        self.dice_bag = dice_bag
        self.shop_items = []
        self.interface = Interface(game)
        # Selected Item Managment
        self.selected_item = None
        self.selected_item_home_x = 0
        self.seleceted_item_home_y = 0
        self.load_scene()
        self.background = Sprite("assets/backdrop.png", 0, 0) #TODO Put this in interface and separate sprites
        self.interface_panel_sprite = Sprite("assets/ui/interface_panel.png", 0, 0)
        self.tt = None
        self.dv = None
        self.applying_sticker = False
        self.sticker = None
        
    
    def load_scene(self):
        # Temp code to place items in shop
        # TODO: When switching from play to shop, randomly generate
        #       items in the shop based on the difficult and level
        self.shop_items = []
        items = []
        for i in range(1, 4):
            items.append(self.generate_shop_item())

        self.shop_items.append(ShopItem(200, 50, items[0], 10))
        self.shop_items.append(ShopItem(280, 50, items[1], 10))
        self.shop_items.append(ShopItem(360, 50, items[2], 3))
        # self.shop_items.append(ShopItem(360, 150, Sticker(520, 15, random.randint(1,6), (255,255,0)), 3))
        # self.shop_items.append(ShopItem(200, 150, Die(520, 15, "dieK").convert_to_colored_die((255,255,0)), 10))
        # self.shop_items.append(ShopItem(280, 150, Die(520, 15, "dieZ").convert_to_colored_die((0,255,0)), 10))
        # self.shop_items.append(ShopItem(200, 250, Chip(520, 15, "stand"), 5))
        # self.shop_items.append(ShopItem(280, 250, GreenD10(520, 15, self.player), 20))
        # for item in self.shop_items:
        #     if isinstance(item.object, Die):
        #         item.object.construct_die()'

    def generate_shop_item(self):
        #TODO: Make this generate appropriate items based on current level
        value = random.randint(1, 100)

        if value < 50:
            if value > 45:
                return Sticker(520, 15, random.randint(1,6), (255,0,0))
            elif value > 30:
                return Sticker(520, 15, random.randint(1,6), (255,255,0))
            elif value > 15:
                return Sticker(520, 15, random.randint(1,6), (0,255,0))
            else:
                return Sticker(520, 15, random.randint(1,6), (255,255,255))
            
        if value > 50 and value < 65:
            if value % 2 == 0:
                return Die(520, 15, "Even Die").convert_to_even_die()
            else:
                return Die(520, 15, "Odd Die").convert_to_odd_die()
            
        if value < 85:
            return Die(520, 15, "Green Die").convert_to_colored_die((0,255,0))
        
        if value < 95:
            return Die(520, 15, "Yellow Die").convert_to_colored_die((255,255,0))
        
        else:
            return Die(520, 15, "Red Die").convert_to_colored_die((255,0,0))
            

    def on_end(self):
        # DO SOMETHING
        return

    def render(self):
        self.surface.fill((3, 82, 11))  # Clear screen every frame
        self.surface.blit(self.background.image, (0, 0))
        self.surface.blit(self.interface_panel_sprite.image, (0,0))
        
        self.dice_bag.draw(self.surface) # Draw Inventory
        self.player.dice_roster.draw(self.surface) # Draw Dice Roster

        if self.dv:
            self.dv.draw(self.surface)
        else:
            self.interface.draw(self.surface) # Draw ShopInterface
            for item in self.shop_items:
                item.draw(self.surface)

            # TEMP CODE TO WORK ON ToolTips
            if self.tt:
                self.tt.draw(self.surface)

            if self.selected_item:  # Draws item if one is selected/"dragging"
                self.selected_item.draw(self.surface)
        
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

            # After apply is clicked from sticker tt and a dice from roster is clicked...
            if self.applying_sticker:
                for slot in self.player.dice_roster.slots: # Pick up die from roster
                    if slot.click_in_bounds(scaled_x, scaled_y):
                        self.dv = DiceViewer(slot.object, self.applying_sticker, self.sticker)
                        return

            # Apply has been clicked and dice viewer is open
            if self.dv and self.applying_sticker and self.sticker:
                self.dv.apply_sticker(scaled_x, scaled_y) # Apply the sticker to the dice
                # Remove sticker from inventory and reset all sticker realted flags
                for slot in self.dice_bag.slots:
                    if slot.object == self.sticker:
                        slot.object = None
                        self.sticker = None
                        self.applying_sticker = False

            if not self.dv: # Prevent clicking UI elements when DV is open

                # Additional logic to prevent items from being picked up and immediately placed
                if self.selected_item:
                    self.place_selected_item()
                else:
                    self.pick_up_item(scaled_x, scaled_y)
                
                if self.interface.playButton.click_in_bounds(scaled_x, scaled_y):
                    self.play()

            self.handle_tooltip_interactions(scaled_x, scaled_y)
                        
            # Interacting with DiceViewer Interface
            if self.dv:
                if self.dv.closeButton.click_in_bounds(scaled_x, scaled_y):
                    self.dv = None
                    return
                if self.dv.flip_button.click_in_bounds(scaled_x, scaled_y):
                    self.dv.flip()
                if self.dv.rotate_left_button.click_in_bounds(scaled_x, scaled_y):
                    self.dv.rotate_left()
                if self.dv.rotate_right_button.click_in_bounds(scaled_x, scaled_y):
                    self.dv.rotate_right()

         
        elif e.type == pygame.MOUSEBUTTONUP and e.button == 1:
            return
                
        elif e.type == pygame.MOUSEMOTION:
            self.move_selected_item(scaled_x, scaled_y)

        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 3: # Right Click

            if not self.dv: # Prevent clicking UI elements when DV is open
                self.open_tool_tip(scaled_x, scaled_y)
            
    def handle_tooltip_interactions(self, scaled_x, scaled_y):

        # Interacting with DiceToolTip Interface
        if isinstance(self.tt, DiceToolTip):
            if self.tt.closeButton.click_in_bounds(scaled_x, scaled_y):
                self.tt = None
                return
            if self.tt.viewButton.click_in_bounds(scaled_x, scaled_y):
                self.dv = DiceViewer(self.tt.object)
                self.tt = None
                return
            if self.tt.buyButton.click_in_bounds(scaled_x, scaled_y): # Buying item
                for item in self.shop_items:
                    if self.tt.object == item.object:
                        item.buy(self.dice_bag, self.player)
                        self.shop_items.remove(item)
                        self.tt = None
                        return
                        
        # Interacting with StickerToolTip Interface
        if isinstance(self.tt, StickerToolTip):
            if self.tt.closeButton.click_in_bounds(scaled_x, scaled_y):
                self.tt = None
                return
            if self.tt.buyButton.click_in_bounds(scaled_x, scaled_y) and self.tt.type == "buy": # Buying item
                for item in self.shop_items:
                    if self.tt.object == item.object:
                        item.buy(self.dice_bag, self.player)
                        self.shop_items.remove(item)
                        self.tt = None
                        return
            if self.tt.applyButton.click_in_bounds(scaled_x, scaled_y) and self.tt.type == "sell": # Buying item
                self.applying_sticker = True
                self.sticker = self.tt.object
                self.tt = None

        # Interacting with ChipToolTip Interface
        if isinstance(self.tt, ChipToolTip):
            if self.tt.closeButton.click_in_bounds(scaled_x, scaled_y):
                self.tt = None
                return
            if self.tt.buyButton.click_in_bounds(scaled_x, scaled_y) and self.tt.type == "buy": # Buying item
                for item in self.shop_items:
                    if self.tt.object == item.object:
                        self.player.money -= item.cost
                        if item.object.type == "stand":
                            self.player.totalStands += 1
                            self.player.availableStands += 1
                        elif item.object.type == "bust":
                            self.player.totalBusts += 1
                            self.player.availableBusts += 1
                        self.shop_items.remove(item)
                        self.tt = None
                        return
        # Interacting with NonPlayableDice ToolTip
        if isinstance(self.tt, NonPlayableToolTip):
            if self.tt.closeButton.click_in_bounds(scaled_x, scaled_y):
                self.tt = None
                return
            if self.tt.buyButton.click_in_bounds(scaled_x, scaled_y): # Buying item
                for item in self.shop_items:
                    if self.tt.object == item.object:
                        item.buy(self.dice_bag, self.player)
                        self.shop_items.remove(item)
                        self.tt = None
                        return

    def open_tool_tip(self, scaled_x, scaled_y):
        # Opens Tooltip from Shop Items
        for item in self.shop_items:
            if item.click_in_bounds(scaled_x, scaled_y):
                if isinstance(item.object, Die):
                    self.tt = DiceToolTip(300, 10, item.object, "buy")
                    return
                if isinstance(item.object, Sticker):
                    self.tt = StickerToolTip(300, 10, item.object, "buy")
                    return
                if isinstance(item.object, Chip):
                    self.tt = ChipToolTip(300, 10, item.object, "buy")
                    return
                else:
                    self.tt = NonPlayableToolTip(300, 10, item.object, "buy")
                    return
                        
        for slot in self.dice_bag.slots:
            if slot.click_in_bounds(scaled_x, scaled_y):
                if isinstance(slot.object, Die):
                    self.tt = DiceToolTip(300, 10, slot.object, "sell")
                    return
                if isinstance(slot.object, Sticker):
                    self.tt = StickerToolTip(300, 10, slot.object, "sell")
                    return
                elif slot.object:
                    self.tt = NonPlayableToolTip(300, 10, slot.object, "sell")
                    return
                
        for slot in self.player.dice_roster.slots: # Clicking on dice in roster
            if slot.click_in_bounds(scaled_x, scaled_y):
                if isinstance(slot.object, Die):
                    self.tt = DiceToolTip(300, 10, slot.object, "sell")
                    return
                if isinstance(slot.object, Sticker):
                    self.tt = StickerToolTip(300, 10, slot.object, "sell")
                    return

    def play(self):
        self.game.get_scene(2).load_scene()
        self.game.change_scene(2)
        
    def move_selected_item(self, scaled_x, scaled_y):
        # Update position of selected item if it exists
        if self.selected_item:
            self.selected_item.x = scaled_x + self.selected_item.offset_x
            self.selected_item.y = scaled_y + self.selected_item.offset_y

    def place_selected_item(self):
        if self.selected_item:
            # Place die in inventory
            for slot in self.dice_bag.slots:
                if slot.collision(self.selected_item.x, self.selected_item.y, self.selected_item.width, self.selected_item.height) and slot.object is None:
                    slot.object = self.selected_item
                    self.selected_item = None
                    return
            # Place die in roster
            for slot in self.player.dice_roster.slots:
                if slot.collision(self.selected_item.x, self.selected_item.y, self.selected_item.width, self.selected_item.height) and slot.object is None:
                    slot.object = self.selected_item
                    self.selected_item = None
                    return
                
    def pick_up_item(self, scaled_x, scaled_y):
        if self.selected_item is None:
            for slot in self.player.dice_roster.slots: # Pick up die from roster
                if slot.click_in_bounds(scaled_x, scaled_y):
                    index = self.player.dice_roster.slots.index(slot)
                    self.selected_item = self.player.dice_roster.slots[index].object
                    self.selected_item.offset_x = slot.object.x - scaled_x
                    self.selected_item.offset_y = slot.object.y - scaled_y

                    self.player.dice_roster.slots[index].object = None
                    self.player.dice_roster.update_dir_arr()
                    return

            for slot in self.dice_bag.slots: # Pick up object from inventory
                if slot.click_in_bounds(scaled_x, scaled_y) and isinstance(slot.object, Die):
                    self.selected_item = slot.object
                    slot.object = None
                    return
                        
    def update(self):
        if self.applying_sticker:
            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
        else:
            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
        self.render()
        self.player.update()
        self.interface.update()