import random

def roll():
    top = random.randint(1,6)

    value_map = {
        1: [2,3,5,4],
        2: [1,4,6,3],
        3: [1,2,6,5],
        4: [5,6,2,1],
        5: [1,3,6,4],
        6: [5,3,2,4]
    }

    top_bottom = []

    top_bottom.append(top)
    top_bottom.append(abs(top-7))

    top = top_bottom[0]
    left = random.choice(value_map.get(top))
    potential_right = value_map.get(top)

    # Final Assignment (Should be fine)
    if potential_right.index(left) >= len(potential_right)-1:
        right = potential_right[0]
    else:
        right = potential_right[potential_right.index(left)+1]

    return top, left, right

for i in range(5):
    print(roll())


