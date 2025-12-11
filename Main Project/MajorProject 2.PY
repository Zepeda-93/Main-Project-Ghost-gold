# Attempting to make a maze type game using the turtle module extension  

import turtle
import math
import os, sys
import random

wn = turtle.Screen()
wn.bgcolor("Black")
wn.title("Ghouls Gold")
wn.setup(700,700)

# Title screen with main menu and level selector
def title_screen():
    while True:
        wn.clear()
        wn.bgcolor("black")
        wn.title("Ghouls Gold")

        title = turtle.Turtle()
        title.hideturtle()
        title.color("gold")
        title.penup()
        title.goto(0, 150)
        title.write("GHOULS GOLD", align="center",
                    font=("Arial", 40, "bold"))

        menu = turtle.Turtle()
        menu.hideturtle()
        menu.color("white")
        menu.penup()
        menu.goto(0, -20)
        menu.write("S - Start Game\n"
                   "L - Level Select\n"
                   "Q - Quit",
                   align="center",
                   font=("Arial", 28, "normal"))

        wn.listen()

        # Local functions for main options
        def start_game():
            title.clear()
            menu.clear()
            wn.clear()
            wn.bgcolor("black")
            raise SystemExit("START_LEVEL_1")

        def open_level_select():
            title.clear()
            menu.clear()
            wn.clear()
            wn.bgcolor("black")
            raise SystemExit("OPEN_LEVEL_SELECT")

        def quit_game():
            title.clear()
            menu.clear()
            wn.clear()
            wn.bgcolor("black")
            turtle.bye()

        wn.onkey(start_game, "s")
        wn.onkey(start_game, "S")
        wn.onkey(open_level_select, "l")
        wn.onkey(open_level_select, "L")
        wn.onkey(quit_game, "q")
        wn.onkey(quit_game, "Q")

        try:
            wn.mainloop()
        except SystemExit as e:
            choice = str(e)

        # Go to level select screen
        if choice == "OPEN_LEVEL_SELECT":
            level_choice = level_select_screen()
            if level_choice == "BACK":
                continue
            else:
                return level_choice

        return choice


# Level Select submenu
def level_select_screen():
    while True:
        wn.clear()
        wn.bgcolor("black")

        title = turtle.Turtle()
        title.hideturtle()
        title.color("gold")
        title.penup()
        title.goto(0, 150)
        title.write("SELECT LEVEL", align="center",
                    font=("Arial", 36, "bold"))

        menu = turtle.Turtle()
        menu.hideturtle()
        menu.color("white")
        menu.penup()
        menu.goto(0, -20)
        menu.write("1 - Level 1\n"
                   "2 - Level 2\n"
                   "3 - Level 3\n"
                   "B - Back",
                   align="center",
                   font=("Arial", 28, "normal"))

        wn.listen()

        def lvl1():
            title.clear()
            menu.clear()
            wn.clear()
            wn.bgcolor("black")
            raise SystemExit("START_LEVEL_1")

        def lvl2():
            title.clear()
            menu.clear()
            wn.clear()
            wn.bgcolor("black")
            raise SystemExit("START_LEVEL_2")

        def lvl3():
            title.clear()
            menu.clear()
            wn.clear()
            wn.bgcolor("black")
            raise SystemExit("START_LEVEL_3")

        def go_back():
            title.clear()
            menu.clear()
            wn.clear()
            wn.bgcolor("black")
            raise SystemExit("BACK")

        wn.onkey(lvl1, "1")
        wn.onkey(lvl2, "2")
        wn.onkey(lvl3, "3")
        wn.onkey(go_back, "b")
        wn.onkey(go_back, "B")

        try:
            wn.mainloop()
        except SystemExit as e:
            return str(e)


# Game Over Screen Function
def game_over_screen(message_text="YOU WIN THE GAME!"):
    wn.clear()
    wn.bgcolor("black")
    wn.title("GAME OVER")

    message = turtle.Turtle()
    message.hideturtle()
    message.color("gold")
    message.penup()
    message.goto(0, 40)
    message.write(message_text, align="center",
                  font=("Arial", 32, "bold"))

    prompt = turtle.Turtle()
    prompt.hideturtle()
    prompt.color("white")
    prompt.penup()
    prompt.goto(0, -40)
    prompt.write("Press R to Restart\nPress Q to Quit",
                 align="center",
                 font=("Arial", 24, "normal"))

    wn.listen()

    def restart():
        wn.clear()
        wn.bgcolor("black")
        raise SystemExit("RESTART")

    def quit_game():
        turtle.bye()

    wn.onkey(restart, "r")
    wn.onkey(restart, "R")
    wn.onkey(quit_game, "q")
    wn.onkey(quit_game, "Q")

    try:
        wn.mainloop()
    except SystemExit as e:
        return str(e)


#Adding images to game
turtle.register_shape("treasure_24.gif")
turtle.register_shape("wall_24.gif")
turtle.register_shape("warrior_right_24.gif")
turtle.register_shape("warrior_left_24.gif")
turtle.register_shape("hammer_24.gif")
turtle.register_shape("Ghost_24_00.gif")
turtle.register_shape("Ghost_24_25.gif")
turtle.register_shape("Ghost_24_50.gif")
turtle.register_shape("Ghost_24_75.gif")
turtle.register_shape("Ghost_24_100.gif")

# Pen (draws walls)
class Pen(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("brown")
        self.penup()
        self.speed(0)

# Player character controlled by user
class Player(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("warrior_right_24.gif")
        self.color("blue")
        self.penup()
        self.speed(0)
        self.gold = 0
        self.hammer_uses = 0

        # Power-up state for shop effects
        self.power_reveal = False       # Reveal ghosts for this level
        self.power_slow = False         # Slow ghosts for this level
        self.power_stun_timer = 0       # Frames remaining for stun (ghosts frozen)

    # Movement
    def go_up(self):
        move_to_x = self.xcor()
        move_to_y = self.ycor() + 24
        if (move_to_x, move_to_y) not in walls:
            self.goto(move_to_x, move_to_y)

    def go_down(self):
        move_to_x = self.xcor()
        move_to_y = self.ycor() - 24
        if (move_to_x, move_to_y) not in walls:
            self.goto(move_to_x, move_to_y)

    def go_left(self):
        move_to_x = self.xcor() - 24
        move_to_y = self.ycor()
        self.shape("warrior_left_24.gif")
        if (move_to_x, move_to_y) not in walls:
            self.goto(move_to_x, move_to_y)

    def go_right(self):
        move_to_x = self.xcor() + 24
        move_to_y = self.ycor()
        self.shape("warrior_right_24.gif")
        if (move_to_x, move_to_y) not in walls:
            self.goto(move_to_x, move_to_y)

    def its_collision(self, other):
        dx = self.xcor() - other.xcor()
        dy = self.ycor() - other.ycor()
        distance = math.sqrt(dx*dx + dy*dy)
        return distance < 5

    # Hammer attack
    def use_hammer(self):
        if self.hammer_uses <= 0:
            print("No hammer uses left!")
            return

        facing = self.shape()
        if facing == "warrior_right_24.gif":
            target = (self.xcor() + 24, self.ycor())
        elif facing == "warrior_left_24.gif":
            target = (self.xcor() - 24, self.ycor())
        else:
            target = (self.xcor(), self.ycor() + 24)

        if target in walls:
            walls.remove(target)
            pen.goto(target)
            pen.color("black")
            pen.shape("square")
            pen.stamp()
            self.hammer_uses -= 1
            print("Hammer used! Remaining:", self.hammer_uses)
        else:
            print("No wall in front to break.")

# creating icon for ghost enemy (persistent-direction wandering)
class Ghost(turtle.Turtle):
    def __init__(self, x, y):
        turtle.Turtle.__init__(self)
        self.penup()
        self.speed(0)
        self.goto(x, y)
        self.shape("Ghost_24_00.gif")
        
        self.move_delay = 11  # ghost movement delay
        self.direction = (24, 0)  # start moving right by default

    # ghost fade in/out
    def update_opacity(self, player):
        d = player.distance(self)

        if d > 150:
            self.shape("Ghost_24_00.gif")
        elif d > 100:
            self.shape("Ghost_24_25.gif")
        elif d > 60:
            self.shape("Ghost_24_50.gif")
        elif d > 30:
            self.shape("Ghost_24_75.gif")
        else:
            self.shape("Ghost_24_100.gif")

    # persistent forward movement
    def random_move(self):
        # delay timer
        if self.move_delay > 0:
            self.move_delay -= 1
            return

        # reset delay
        self.move_delay = 11

        gx, gy = self.xcor(), self.ycor()
        dx, dy = self.direction

        # Try going forward
        forward_x = gx + dx
        forward_y = gy + dy

        if (forward_x, forward_y) not in walls:
            # continue moving forward
            self.goto(forward_x, forward_y)
            return

        # Forward blocked → pick a new direction
        possible_directions = [
            (24, 0),
            (-24, 0),
            (0, 24),
            (0, -24)
        ]

        # Shuffle for unpredictability
        random.shuffle(possible_directions)

        for ndx, ndy in possible_directions:
            new_x = gx + ndx
            new_y = gy + ndy

            if (new_x, new_y) not in walls:
                self.direction = (ndx, ndy)
                self.goto(new_x, new_y)
                return

        # Ghost will sit until a path opens
        return

# Treasure
class Treasure(turtle.Turtle):
    def __init__(self, x, y):
        super().__init__()
        self.shape("treasure_24.gif")
        self.color("gold")
        self.penup()
        self.speed(0)
        self.gold = 100
        self.goto(x, y)

    def destroy(self):
        self.goto(2000, 2000)
        self.hideturtle()

# Hammer item
class Hammer(turtle.Turtle):
    def __init__(self, x, y):
        super().__init__()
        self.shape("hammer_24.gif")
        self.penup()
        self.speed(0)
        self.goto(x, y)

    def destroy(self):
        self.goto(2000, 2000)
        self.hideturtle()


# Shop screen (after each level, before next level)
def shop_screen(player):
    wn.clear()
    wn.bgcolor("black")

    shop = turtle.Turtle()
    shop.hideturtle()
    shop.color("gold")
    shop.penup()
    shop.goto(0, 150)
    shop.write("SHOP — Spend Your Gold!", align="center", font=("Arial", 32, "bold"))

    menu = turtle.Turtle()
    menu.hideturtle()
    menu.color("white")
    menu.penup()
    menu.goto(0, -20)
    menu.write(
        "1 - Hammer +1 (50 gold)\n"
        "2 - Reveal Ghosts (75 gold)\n"
        "3 - Ghost Stun (150 gold)\n"
        "4 - Ghost Slow (100 gold)\n"
        "S - Skip Shop",
        align="center",
        font=("Arial", 24, "normal")
    )

    info = turtle.Turtle()
    info.hideturtle()
    info.color("cyan")
    info.penup()
    info.goto(0, -140)
    info.write(f"Current Gold: {player.gold}", align="center", font=("Arial", 20, "normal"))

    shop_choice = None

    # Updates shop gold display when buying items
    def refresh_gold():
        info.clear()
        info.write(f"Current Gold: {player.gold}", align="center", font=("Arial", 20, "normal"))

    # Buy +1 hammer use
    def buy_1():
        nonlocal shop_choice
        if player.gold >= 50:
            player.gold -= 50
            player.hammer_uses += 1
            print("Bought Hammer +1")
            refresh_gold()
        else:
            print("Not enough gold for Hammer +1 (50)!")

    # Buy reveal ghosts for this level
    def buy_2():
        nonlocal shop_choice
        if player.gold >= 75:
            player.gold -= 75
            player.power_reveal = True
            print("Bought Reveal Ghosts (this level)")
            refresh_gold()
        else:
            print("Not enough gold for Reveal Ghosts (75)!")

    # Buy ghost stun for 5 seconds
    def buy_3():
        nonlocal shop_choice
        if player.gold >= 150:
            player.gold -= 150
            player.power_stun_timer = 5 * 30  
            print("Bought Ghost Stun (5 seconds)")
            refresh_gold()
        else:
            print("Not enough gold for Ghost Stun (150)!")

    # Buy ghost slow for this level
    def buy_4():
        nonlocal shop_choice
        if player.gold >= 100:
            player.gold -= 100
            player.power_slow = True
            print("Bought Ghost Slow (this level)")
            refresh_gold()
        else:
            print("Not enough gold for Ghost Slow (100)!")

    # Skip the shop and go to the next level
    def skip_shop():
        nonlocal shop_choice
        shop_choice = "DONE"

    wn.listen()
    wn.onkey(buy_1, "1")
    wn.onkey(buy_2, "2")
    wn.onkey(buy_3, "3")
    wn.onkey(buy_4, "4")
    wn.onkey(skip_shop, "s")
    wn.onkey(skip_shop, "S")

    while shop_choice is None:
        wn.update()

    wn.clear()
    wn.bgcolor("black")


# Run title screen first
choice = title_screen()

# Level selection based on title screen choice
if choice == "START_LEVEL_1":
    current_level = 1
elif choice == "START_LEVEL_2":
    current_level = 2
elif choice == "START_LEVEL_3":
    current_level = 3
else:
    current_level = 1  # fallback if something weird happens


# Add levels
levels = [""]

level_1 = [
"XXXXXXXXXXXXXXXXXXXXXXXXX",
"XX                     XX",
"XXXXXXX   XXXXXXXXXXX   X",
"XXXXX     XXXXXXXXXXXXX X",
"XXXXXXXX             XX X",
"XXXXX    XXXXXXXXXX  XXPX",
"X    XXXXXXXXXXX     XXXX",
"X    G            XXXX XX",
"XX  XX  XXXXXXXX   XXX XX",
"XX  XX  XXXXXXXX       XX",
"X   XX   XX  XXX   XXX XX",
"XX      XXX  XXX   XXX XX",
"XXXXXXXXXXX          XXXX",
"XXX   TXXXX  XXXX      XX",
"XXX XXXXXXX  XXXXXXXX  XX",
"X     XXXXX  XXXXXXXX  XX",
"X XXX XXXXX  XXXXXX    XX",
"X XXX XX XX   XXXXXX   XX",
"XXXXX    XXX   XXXXX   XX",
"XXXXXXXX X       XXXXXXXX",
"XXT XXXX    XXX    XXXXXX",
"XX  XX    XXXXXXX   XXXXX",
"XX      XXXXXXXXX      XX",
"XXXXXXXXXXXXXXXXXXXX   XX",
"XXXXXXXXXXXXXXXXXXXXXXXXX"
]

level_2 = [
"XXXXXXXXXXXXXXXXXXXXXXXXX",
"X   X     XXXXX     X  TX",
"X X X XXX XXXXX XXX X XXX",
"X X   XH               GX",
"X XXX XXXXX XXXXXX XXXXXX",
"X   X     X   XX       XX",
"XXX XXXXX XXX XX XXXXX XX",
"X   X   X     XX X   X  X",
"X XXX X X XXXXX X X XXXXX",
"X   X X X     X X X     X",
"X X X X XXXXX X XXX XXXXX",
"X X   X     X X   X     X",
"X XXXXX XXX X XXXXX XXX X",
"X     X X   X     X X   X",
"XXXXX X X XXXXXXXX X XXXX",
"X   XTX X      XX  X    X",
"X X XXX XXXXX XXX XXXXX X",
"X X     X   X   X     X X",
"X XXXXXX X XXXTXXXXX XXXX",
"X       X X   X     X   X",
"X XXXXXX X XXXXXXX XXXXXX",
"X         X       X     X",
"XXXX X XXXXXXXXX XXX XXXX",
"X P     XG        X    GX",
"XXXXXXXXXXXXXXXXXXXXXXXXX"
]

level_3 = [
"XXXXXXXXXXXXXXXXXXXXXXXXX",
"X        XXXX   HXG     X",
"X XXX X XXXX  X XXX XXX X",
"X X   X     X X   X X   X",
"X X XXXXXXX X XXX X X X X",
"X X     X   X   X   X X X",
"X XXXXX X XXXXX XXXXX X X",
"X   X   X     X     X X X",
"XXX X XXXXXXX X XXXXX X X",
"X   XP      X X     X T X",
"X XXXXXXXXXXX XXXXX XXXXX",
"X     X   X X   X      GX",
"XXXXX X X X XXX X XXXXXXX",
"X   X X X     X     X   X",
"X X X X XXXXX XXXXX XXX X",
"X X XTX   X    HX   X X X",
"X X XXX X X XXXXX X X X X",
"X X     X X   X   X   X X",
"X XXXXXXX XXX X XXXXX XXX",
"X       X     X     X   X",
"X XXXXX XXXXX XXXXX XXX X",
"X   X       X       X   X",
"XXX X XXXXX X XXX XXXXX X",
"XT  X     X    GX     XTX",
"XXXXXXXXXXXXXXXXXXXXXXXXX",
]

treasures = []
hammers = []
ghosts = []
levels.append(level_1)
levels.append(level_2)
levels.append(level_3)

# Build maze from level layout
def setup_maze(level):
    for y in range(len(level)):
        for x in range(len(level[y])):
            character = level[y][x]
            screen_x = -288 + (x * 24)
            screen_y = 288 - (y * 24)

            if character == "X":
                pen.goto(screen_x, screen_y)
                pen.shape("wall_24.gif")
                pen.stamp()
                walls.append((screen_x, screen_y))

            if character == "P":
                player.goto(screen_x, screen_y)

            if character == "T":
                treasures.append(Treasure(screen_x, screen_y))

            if character == "H":
                hammers.append(Hammer(screen_x, screen_y))

            if character == "G":
                ghosts.append(Ghost(screen_x, screen_y))

# Load level tiles, reset lists, and apply reveal power-up
def load_level(level_number):
    global walls, treasures, hammers, ghosts
    pen.clearstamps()
    walls = []
    treasures = []
    hammers = []
    ghosts = []
    setup_maze(levels[level_number])

    # If reveal power-up is active → ghosts always fully visible at start of this level
    if player.power_reveal:
        for ghost in ghosts:
            ghost.shape("Ghost_24_100.gif")

# Create pen, player, and wall list after we know which level we're on
pen = Pen()
player = Player()
walls = []

load_level(current_level)

turtle.listen()
turtle.onkey(player.go_left,"Left")
turtle.onkey(player.go_right,"Right")
turtle.onkey(player.go_up,"Up")
turtle.onkey(player.go_down,"Down")
turtle.onkey(player.use_hammer, "space")

wn.tracer(0)

# Main game loop
while True:
    # Treasure pickup
    for treasure in treasures[:]:
        if player.its_collision(treasure):
            player.gold += treasure.gold
            print("Player Gold:", player.gold)
            treasure.destroy()
            treasures.remove(treasure)

    # Hammer pickup
    for hammer in hammers[:]:
        if player.its_collision(hammer):
            player.hammer_uses = 2
            print("Hammer acquired! Uses:", player.hammer_uses)
            hammer.destroy()
            hammers.remove(hammer)

    # Ghost updates for movement and power-up effects
    for ghost in ghosts:
        # Only use fading opacity if reveal power-up is NOT active
        if not player.power_reveal:
            ghost.update_opacity(player)

        # Stun: ghosts don't move while stun timer is active
        if player.power_stun_timer > 0:
            # Just visual, no movement
            continue
        else:
            # Slow effect makes ghosts move with a bigger delay
            if player.power_slow:
                ghost.move_delay = max(ghost.move_delay, 25)  # slower ghosts when slowed
            ghost.random_move()

        # Collision check — ghosts only lethal if NOT stunned
        if player.its_collision(ghost) and player.power_stun_timer <= 0:
            print("YOU DIED")
            result = game_over_screen("YOU DIED")
            if result == "RESTART":
                os.execl(sys.executable, sys.executable, *sys.argv)
            else:
                quit()

    # Decrease stun timer if active (counts down frames)
    if player.power_stun_timer > 0:
        player.power_stun_timer -= 1

    # Level completion logic (no treasures left)
    if len(treasures) == 0:
        # If there is another level, open shop then go to next level
        if current_level < len(levels) - 1:
            shop_screen(player)

            # Reset level-specific powers for the next level run
            player.power_reveal = False
            player.power_slow = False
            player.power_stun_timer = 0

            current_level += 1
            print("Loading Next Level...")
            load_level(current_level)
        else:
            # All levels cleared → game win screen
            result = game_over_screen("YOU WIN THE GAME!")
            if result == "RESTART":
                os.execl(sys.executable, sys.executable, *sys.argv)
            break

    wn.update()

wn.mainloop()
