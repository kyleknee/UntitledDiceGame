import pygame
import random
from Sprite import Sprite
import numpy

class Face:
    def __init__(self, id, value, color):
        self.id = id
        self.value = value
        self.color = color
        self.color_code = None

class Die():
    def __init__(self, x, y, name):
        self.x = x
        self.y = y
        self.face_color = None
        self.width = 84
        self.height = 84
        self.name = name
        self.dragging = False
        self.scored = False
        self.offset_x = 0
        self.offset_y = 0
        self.initial_position = (x, y)
        self.active = False # Flag to draw dice in play area
        self.faces = [
            Face("001", 1, (255,255,255)),
            Face("002", 2, (255,255,255)),
            Face("003", 3, (255,255,255)),
            Face("004", 4, (255,255,255)),
            Face("005", 5, (255,255,255)),
            Face("006", 6, (255,255,255))
        ]
        self.value_map = {
            "001": ["002","003","005","004"],
            "002": ["001","004","006","003"],
            "003": ["001","002","006","005"],
            "004": ["005","006","002","001"],
            "005": ["001","003","006","004"],
            "006": ["005","003","002","004"]
        }
        self.color_codes = {
            (255,255,255): "w",
            (255,0,0): "r",
            (0,255,0): "g",
            (255,255,0): "y"
        }

        self.top_sprite = None
        self.left_sprite = None
        self.right_sprite = None
        self.top_id, self.left_id, self.right_id = self.construct_die()
        self.value = next(face.value for face in self.faces if face.id == self.top_id)
        self.inventory_sprite = Sprite(f"assets/dice_sprites/wdie/winv{self.value}.png", 0, 0)

    def draw(self, surface):
        surface.blit(self.right_sprite.image, (self.x, self.y))
        surface.blit(self.left_sprite.image, (self.x, self.y))
        surface.blit(self.top_sprite.image, (self.x, self.y))

    def draw_inv(self, surface, xy):
        self.inventory_sprite = Sprite(f"assets/dice_sprites/wdie/winv{self.value}.png", 0, 0)
        surface.blit(self.inventory_sprite.image, (xy[0], xy[1]))

        img = self.inventory_sprite.image

        if self.scored:
            def greyscale(surface):
                img = surface.copy()
                pygame.transform.threshold(
                    img,
                    surface,
                    (255, 255, 255, 255),     # exact opaque white
                    (60, 60, 60, 60),             # zero tolerance → exact match only
                    (111,111,111),
                    1,
                    None,
                    False
                )
                return img
            s = greyscale(img)
            surface.blit(s, (xy[0], xy[1]))

    def click_in_bounds(self, x, y):
        return (self.x <= x <= self.x + self.width and self.y <= y <= self.y + self.height)
    
    def change_face(self, id, value, color):
        for face in self.faces:
            if face.id == id:
                face.color = color
                face.value = value

    def update_faces(self):
        top = None
        left = None
        right = None
        for face in self.faces:
            if face.id == self.left_id:
                left = face
            elif face.id == self.top_id:
                top = face
            elif face.id == self.right_id:
                right = face

        self.value = top.value
        self.face_color = top.color
        self.top_sprite = Sprite(f"assets/dice_sprites/{self.color_codes[top.color]}die/{self.color_codes[top.color]}top{top.value}.png", 0, 0)
        self.left_sprite = Sprite(f"assets/dice_sprites/{self.color_codes[left.color]}die/{self.color_codes[left.color]}left{left.value}.png", 0, 0)
        self.right_sprite = Sprite(f"assets/dice_sprites/{self.color_codes[right.color]}die/{self.color_codes[right.color]}right{right.value}.png", 0, 0)
        return self.top_id, self.left_id, self.right_id
    
    def roll(self):
        self.top_id = self.faces[random.randint(1,6)-1].id
        self.left_id = random.choice(self.value_map.get(self.top_id))
        potential_right = self.value_map.get(self.top_id)
        
        # Final Assignment (Should be fine)
        if potential_right.index(self.left_id) >= len(potential_right)-1:
            self.right_id = potential_right[0]
        else:
            self.right_id = potential_right[potential_right.index(self.left_id)+1]

        return self.update_faces()

    def construct_die(self, id=None):
        # Assigns correct sprites for die based on the value (of top face)
        if id:
            self.top_id = id
        else:
            self.top_id = random.choice(self.faces).id
        # Maybe give left id the same treatment as top
        self.left_id = random.choice(self.value_map.get(self.top_id))
        potential_right = self.value_map.get(self.top_id)
        
        # Final Assignment (Should be fine)
        if potential_right.index(self.left_id) >= len(potential_right)-1:
            self.right_id = potential_right[0]
        else:
            self.right_id = potential_right[potential_right.index(self.left_id)+1]

        return self.update_faces()

    def flip(self):
        # = next(face.value for face in self.faces if face.id == self.top_id)
        # Get bottom id, and set top_id = left_id
        # set left_id = bottom_id
        # determine right_id
        bottom_id = "00" + str(abs(int(next(face.id for face in self.faces if face.id == self.top_id))-7))
        self.top_id = self.left_id
        self.left_id = bottom_id
        potential_right = self.value_map.get(self.top_id)
        
        # Final Assignment (Should be fine)
        if potential_right.index(self.left_id) >= len(potential_right)-1:
            self.right_id = potential_right[0]
        else:
            self.right_id = potential_right[potential_right.index(self.left_id)+1]

        return self.update_faces()

    def rotate_left(self):
        self.left_id = self.right_id
        potential_right = self.value_map.get(self.top_id)
        
        # Final Assignment (Should be fine)
        if potential_right.index(self.left_id) >= len(potential_right)-1:
            self.right_id = potential_right[0]
        else:
            self.right_id = potential_right[potential_right.index(self.left_id)+1]

        return self.update_faces()

    def rotate_right(self):
        self.right_id = self.left_id
        potential_left = self.value_map.get(self.top_id)
        if potential_left.index(self.right_id) == 0:
            self.left_id = potential_left[len(potential_left)-1]
        else:
            self.left_id = potential_left[potential_left.index(self.right_id)-1]

        return self.update_faces()
    
    def collision(self, x, y, width, height):
        return (
            self.x < x + width and
            self.x + self.width > x and
            self.y < y + height and
            self.y + self.height > y
        )

    def reposition(self, die_arr):
        polygon = [(135, 10), (600,10), (135,216), (600,216)]
        points = self.generate_positions_in_polygon(polygon)
        zipped = zip(die_arr, points)
        for z in zipped:
            if z[0].scored:
                continue
            z[0].x, z[0].y = z[1][0], z[1][1]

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

    def random_point_in_bbox(self, polygon):
        """Returns a random point inside the polygon's bounding box"""
        xs = [p[0] for p in polygon]
        ys = [p[1] for p in polygon]
        return random.uniform(min(xs), max(xs)), random.uniform(min(ys), max(ys))

    def generate_positions_in_polygon(self, polygon, count=6, min_dist=65, max_tries=5000):
        """
        Generates `count` random (x,y) points inside polygon,
        spaced at least `min_dist` apart.
        """
        points = []

        tries = 0
        while len(points) < count and tries < max_tries:
            tries += 1

            x, y = self.random_point_in_bbox(polygon)

            # must be inside the polygon
            if not self.point_in_polygon(x, y, polygon):
                continue

            # must not be too close to other points
            too_close = False
            for px, py in points:
                if (x - px)**2 + (y - py)**2 < min_dist**2:
                    too_close = True
                    break
            if too_close:
                continue

            # accept point
            points.append((x, y))

        return points

    def convert_to_colored_die(self, color):
        for face in self.faces:
            face.color = color
        self.update_faces()
        if color == (255,0,0):
            self.name = "Red Die"
        elif color == (255,255,0):
            self.name = "Yellow Die"
        elif color == (0,255,0):
            self.name = "Green Die"
        return self
    
    def convert_to_even_die(self):
        for face in self.faces:
            if face.value % 2 != 0:
                face.value += 1
        self.update_faces()
        self.name = "Even Die"
        return self
    
    def convert_to_odd_die(self):
        for face in self.faces:
            if face.value % 2 == 0:
                face.value -= 1
        self.update_faces()
        self.name = "Odd Die"
        return self





    # def old_draw(self, surface):

    #     WHITE = self.color
    #     GRAY = (220, 220, 220)
    #     BLACK = (0, 0, 0)

    #     """Draws a die face at (x, y) with given size and value (1 to 6)."""
    #     # Draw square
    #     if self.scored:
    #         pygame.draw.rect(surface, GRAY, (self.x, self.y, self.width, self.height))
    #     else:
    #         pygame.draw.rect(surface, WHITE, (self.x, self.y, self.width, self.height))
    #     pygame.draw.rect(surface, BLACK, (self.x, self.y, self.width, self.height), 2)

    #     # Pip (dot) radius
    #     r = self.height // 10  

    #     # Positions relative to die square
    #     cx, cy = self.x + self.width // 2, self.y + self.height // 2  # center
    #     left = self.x + self.width // 4
    #     right = self.x + 3 * self.width // 4
    #     top = self.y + self.width // 4
    #     bottom = self.y + 3 * self.width // 4

    #     # Define pip layouts
    #     positions = {
    #         1: [(cx, cy)],
    #         2: [(left, top), (right, bottom)],
    #         3: [(left, top), (cx, cy), (right, bottom)],
    #         4: [(left, top), (right, top), (left, bottom), (right, bottom)],
    #         5: [(left, top), (right, top), (cx, cy), (left, bottom), (right, bottom)],
    #         6: [(left, top), (right, top), (left, cy), (right, cy), (left, bottom), (right, bottom)],
    #     }

    #     # Draw pips
    #     for (px, py) in positions[self.value]:
    #         pygame.draw.circle(surface, BLACK, (px, py), r)