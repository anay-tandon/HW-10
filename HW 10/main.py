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
