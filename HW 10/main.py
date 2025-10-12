import pgzrun
import random

Font_Option = (255, 255, 255)
WIDTH = 801
HEIGHT = 600
TITLE = "Shooting Star Game"

CENTRE_X = WIDTH/2
CENTRE_Y = HEIGHT/2
CENTRE = (CENTRE_X, CENTRE_Y)
FINAL_LEVEL = 6
START_SPEED = 10
ITEMS = ["Saturn", "Mars", "Pluto", "Moon"]

game_over = False
game_complete = False
current_level = 1

items = []
animations = []

def draw():
    global items, current_level, game_over, game_complete
    screen.clear()
    screen.blit("background", (0, 0))

    if game_over:
        display_message("Game Over! ", "Try Again!")
    elif game_complete:
        display_message("Congratulations!", "You Win!")
    else:
        for item in items:
            item.draw()

def display_message(main_message, sub_message):
    screen.draw.text(main_message, center = CENTRE, fontsize=60, color= "white")
    screen.draw.text(sub_message, center = (CENTRE_X, CENTRE_Y + 30), fontsize = 30, color = "white")

def make_items(number_of_extra_items):
    items_to_create = get_option_to_create(number_of_extra_items)
    new_items = create_items(items_to_create)
    layout_items(new_items)
    animate_items(new_items)
    return new_items

def get_option_to_create(number_of_extra_items):
    items_to_create = ["sun"]
    for i in range(0, number_of_extra_items):
        random_option = random.choice(ITEMS)
        items_to_create.append(random_option)
    return items_to_create

def create_items(items_to_create):
    new_items = []
    for option in items_to_create:
        item = Actor(option + "img")
        new_items.append(item)
    return new_items
def display_message(main_message, sub_message):
    screen.draw.text(main_message, center = CENTRE, fontsize=60, color= "white")
    screen.draw.text(sub_message, center = (CENTRE_X, CENTRE_Y + 30), fontsize = 30, color = "white")

