import pygame
from Sprite import Sprite
from ui.Button import Button

class DiceViewer:
    def __init__(self, die, applying=False, sticker=None):
        self.x = 0
        self.y = 0
        self.die = die
        self.dice_x = 640 / 2 - 32
        self.dice_y = 360 / 2 - 64
        self.applying_sticker = applying
        self.sticker = sticker
        # self.scale = 1.5 # Increase to decrease size (scale is a bad name)
        # # Dice Value Handlers
        # self.side_faces = [1,5,6,2]
        # self.top_faces = [4,3]
        # self.side_pointer_left = 1
        # self.side_pointer_right = 2
        # self.top_pointer = 0
        # # Load Spirtes (Probably do this somewhere else)
        # self.all_sprites = {}
        # self.load_sprites()
        self.top_id, self.left_id, self.right_id = die.top_id, die.left_id, die.right_id
        self.top_sprite = die.top_sprite
        self.left_sprite = die.left_sprite
        self.right_sprite = die.right_sprite
        self.flip_button = Button(self.dice_x + 13, 50, 64, 64, (255,255,255), "", (255,255,255), None, "assets/ui/flip_b.png")
        self.rotate_right_button= Button(self.dice_x - 64, 140, 64, 64, (255,255,255), "", (255,255,255), None, "assets/ui/rotate_b_r.png")
        self.rotate_left_button= Button(self.dice_x + 80, 140, 64, 64, (255,255,255), "", (255,255,255), None, "assets/ui/rotate_b_l.png")
        self.closeButton = Button(440, 25, 50, 50, (0,0,0), "", (255,255,255), None, "assets/ui/tt_close_b.png")
        

    def load_sprites(self):
        return

    def draw(self, surface):
        surface.blit(self.left_sprite.image, (self.dice_x, self.dice_y))
        surface.blit(self.right_sprite.image, (self.dice_x, self.dice_y))
        surface.blit(self.top_sprite.image, (self.dice_x, self.dice_y))
        self.flip_button.draw(surface)
        self.rotate_left_button.draw(surface)
        self.rotate_right_button.draw(surface)
        self.closeButton.draw(surface)

    def rotate_right(self):
        self.top_id, self.left_id, self.right_id = self.die.rotate_right()
        self.top_sprite = self.die.top_sprite
        self.left_sprite = self.die.left_sprite
        self.right_sprite = self.die.right_sprite

    def rotate_left(self):
        self.top_id, self.left_id, self.right_id = self.die.rotate_left()
        self.top_sprite = self.die.top_sprite
        self.left_sprite = self.die.left_sprite
        self.right_sprite = self.die.right_sprite
    
    def flip(self):
        self.top_id, self.left_id, self.right_id = self.die.flip()
        self.top_sprite = self.die.top_sprite
        self.left_sprite = self.die.left_sprite
        self.right_sprite = self.die.right_sprite

    def face_clicked(self, x, y):
        # Temp code that determines which face was clicked
        top_poly = [(330,120),(361,136),(331,150),(300,135)]
        left_poly = [(300,135),(331,150),(330,195),(300,180)]
        right_poly = [(332,152),(361,136),(361,180),(330,195)]
        if self.point_in_polygon(x,y,top_poly):
            return self.top_id
        elif self.point_in_polygon(x,y,left_poly):
            return self.left_id
        elif self.point_in_polygon(x,y,right_poly):
            return self.right_id
        else:
            return
        
    def apply_sticker(self, x, y):
        if self.applying_sticker and self.sticker:
            face_id = self.face_clicked(x,y)
            for face in self.die.faces:
                if face.id == face_id:
                    self.die.value = self.sticker.value
                    self.die.change_face(face_id, self.sticker.value, self.sticker.color)
                    self.die.update_faces()
                    self.top_sprite = self.die.top_sprite
                    self.left_sprite = self.die.left_sprite
                    self.right_sprite = self.die.right_sprite
                    return

    def point_in_polygon(self, x, y, polygon):
        """Ray casting algorithm"""
        inside = False
        j = len(polygon) - 1
        for i in range(len(polygon)):
            xi, yi = polygon[i]
            xj, yj = polygon[j]

            if ((yi > y) != (yj > y)) and \
            (x < (xj - xi) * (y - yi) / (yj - yi + 1e-12) + xi):
                inside = not inside
            j = i
        return inside

    def update(self):
        return
    

# OLD DICE VIEW CODE FROM SHOP
        # self.dice_viewer = None
        # self.close_dice_viewer_button = Button(580, 10, 40, 40, (210, 0, 0), "x", (255,255,255))
        # self.dv_rotate_right = Button(100, 150, 40, 40, (255, 255, 255), "<-", (0,0,0))
        # self.dv_rotate_left = Button(450, 150, 40, 40, (255, 255, 255), "->", (0,0,0))
        # if self.dice_viewer is not None:
        #     self.dice_viewer.draw(self.surface)
        #     self.close_dice_viewer_button.draw(self.surface)
        #     self.dv_rotate_left.draw(self.surface)
        #     self.dv_rotate_right.draw(self.surface)




# side_faces = [1,5,6,2]
# top_faces = [4,3]

# side_pointer_x = 3
# side_pointer_y = 0
# top_pointer = 0

# print(side_faces[side_pointer_x], side_faces[side_pointer_y], top_faces[top_pointer])

# def rotate(side_pointer_x, side_pointer_y, side_faces):
#     x = 0
#     y = 0
#     if side_pointer_x + 1 >= len(side_faces):
#         x=0
#     else:
#         x = side_pointer_x + 1
#     if side_pointer_y + 1 >= len(side_faces):
#         y=0
#     else:
#         y = side_pointer_y + 1

#     return x, y


# print(rotate(side_pointer_x, side_pointer_y, side_faces))

# # Flip just needs to reverse top_faces, no pointer needed! (Always display index 0)


# def draw(self, surface):
#         # Top
#         pygame.draw.polygon(surface, (235, 235, 235), [tuple(i/self.scale for i in (self.dice_x + 191, self.dice_y + 22)),
#                                                         tuple(i/self.scale for i in (self.dice_x + 354, self.dice_y + 74)), 
#                                                         tuple(i/self.scale for i in (self.dice_x + 216, self.dice_y + 148)), 
#                                                         tuple(i/self.scale for i in (self.dice_x + 58, self.dice_y + 90))], 0)
#         # Left Face
#         pygame.draw.polygon(surface, (245, 245, 245), [tuple(i/self.scale for i in (self.dice_x + 58, self.dice_y + 90)), 
#                                                        tuple(i/self.scale for i in (self.dice_x + 216, self.dice_y + 148)), 
#                                                        tuple(i/self.scale for i in (self.dice_x + 217, self.dice_y + 345)), 
#                                                        tuple(i/self.scale for i in (self.dice_x + 58, self.dice_y + 265))], 0)
#         # Right Face
#         pygame.draw.polygon(surface, (255, 255, 255), [tuple(i/self.scale for i in (self.dice_x + 216, self.dice_y + 148)), 
#                                                        tuple(i/self.scale for i in (self.dice_x + 354, self.dice_y + 74)), 
#                                                        tuple(i/self.scale for i in (self.dice_x + 355, self.dice_y + 255)), 
#                                                        tuple(i/self.scale for i in (self.dice_x + 217, self.dice_y + 345))], 0)
        
#         def draw_pips(face, face_center, x_off, y_off, val):
#             pip_radius = 8 / self.scale
#             cx, cy = face_center
#             ox, oy = x_off / self.scale, y_off / self.scale

#             top_positions = {
#                 3: [(cx - 0.5*ox, cy - 1.5*oy), (cx, cy), (cx + 0.5*ox, cy + 1.5*oy)],
#                 4: [(cx - 0.5*ox, cy - oy), (cx + 2.5*ox, cy),
#                     (cx - 3*ox, cy + 0.5*oy), (cx + 0.1*ox, cy + 1.5*oy)],
#             }

#             left_positions = {
#                 1: [(cx, cy)],
#                 2: [(cx - 1.5*ox, cy - 2*oy), (cx + ox, cy + 2*oy)],
#                 5: [(cx - ox, cy - oy), (cx + ox, cy - oy), (cx, cy),
#                     (cx - ox, cy + oy), (cx + ox, cy + oy)],
#                 6: [(cx - ox, cy - oy), (cx, cy - oy), (cx + ox, cy - oy),
#                     (cx - ox, cy + oy), (cx, cy + oy), (cx + ox, cy + oy)]
#             }

#             right_positions = {
#                 1: [(cx, cy)],
#                 2: [(cx + 1.5*ox, cy - 2.5*oy), (cx - ox, cy + 2.5*oy)],
#                 5: [(cx - 1.5*ox, cy - 1.5*oy), (cx + 1.5*ox, cy - 2.5*oy), (cx, cy),
#                     (cx - 1.5*ox, cy + 3*oy), (cx + 1.5*ox, cy + 1.5*oy)],
#                 6: [(cx - ox, cy - oy), (cx, cy - oy), (cx + ox, cy - oy),
#                     (cx - ox, cy + oy), (cx, cy + oy), (cx + ox, cy + oy)]
#             }

#             if face == "Right":
#                 for pos in right_positions[val]:
#                     pygame.draw.circle(surface, (0, 0, 0), pos, pip_radius)
#             elif face == "Top":
#                 for pos in top_positions[val]:
#                     pygame.draw.circle(surface, (0, 0, 0), pos, pip_radius)
#             else:
#                 for pos in left_positions[val]:
#                     pygame.draw.circle(surface, (0, 0, 0), pos, pip_radius)

#         # --- Draw Pips per Face ---
#         # Right face (facing viewer)
#         draw_pips("Right", ((self.dice_x + 285) / self.scale, (self.dice_y + 210) / self.scale), 25, 25, 5)

#         # Left face (slightly darker, so smaller offset)
#         draw_pips("Left", ((self.dice_x + 140) / self.scale, (self.dice_y + 210) / self.scale), 25, 25, 5)

#         # Top face (flatter, horizontal spread)
#         draw_pips("Top", ((self.dice_x + 205) / self.scale, (self.dice_y + 80) / self.scale), 25, 25, 4)

