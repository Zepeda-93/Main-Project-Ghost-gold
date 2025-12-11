# Attempting to make a maze type game using the turtle module extension  

import turtle
import math
import os, sys
import random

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

        # Local functions for menu choices
        def start_game():
            wn.clear()
            wn.bgcolor("black")
            raise SystemExit("START_LEVEL_1")

        def open_level_select():
            wn.clear()
            wn.bgcolor("black")
            raise SystemExit("OPEN_LEVEL_SELECT")

        def quit_game():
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

        if choice == "OPEN_LEVEL_SELECT":
            selection = level_select_screen()
            if selection == "BACK":
                continue
            else:
                return selection

        return choice


# Level Select screen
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

        def lvl1(): raise SystemExit("START_LEVEL_1")
        def lvl2(): raise SystemExit("START_LEVEL_2")
        def lvl3(): raise SystemExit("START_LEVEL_3")
        def go_back(): raise SystemExit("BACK")

        wn.onkey(lvl1, "1")
        wn.onkey(lvl2, "2")
        wn.onkey(lvl3, "3")
        wn.onkey(go_back, "b")
        wn.onkey(go_back, "B")

        try:
            wn.mainloop()
        except SystemExit as e:
            return str(e)


# Window Setup
wn = turtle.Screen()
wn.bgcolor("Black")
wn.title("Ghouls Gold")
wn.setup(700,700)


# Game Over Screen
def game_over_screen(message_text="YOU WIN THE GAME!"):
    wn.clear()
    wn.bgcolor("black")
    wn.title("GAME OVER")

    text = turtle.Turtle()
    text.hideturtle()
    text.color("gold")
    text.penup()
    text.goto(0, 40)
    text.write(message_text, align="center",
               font=("Arial", 32, "bold"))

    prompt = turtle.Turtle()
    prompt.hideturtle()
    prompt.color("white")
    prompt.penup()
    prompt.goto(0, -40)
    prompt.write("Press R to Restart\nPress Q to Quit",
                 align="center",
                 font=("Arial", 24, "normal"))

    def restart():
        raise SystemExit("RESTART")

    def quit_game():
        turtle.bye()

    wn.listen()
    wn.onkey(restart, "r")
    wn.onkey(restart, "R")
    wn.onkey(quit_game, "q")
    wn.onkey(quit_game, "Q")

    try:
        wn.mainloop()
    except SystemExit as e:
        return str(e)


# Image registration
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


# Pen Class (draws walls)
class Pen(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("brown")
        self.penup()
        self.speed(0)


# Player Class
class Player(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("warrior_right_24.gif")
        self.color("blue")
        self.penup()
        self.speed(0)
        self.gold = 0
        self.hammer_uses = 0

        # Power-up states
        self.power_reveal = False
        self.power_slow = False
        self.power_stun_timer = 0

    # Movement
    def go_up(self):
        nx = self.xcor()
        ny = self.ycor() + 24
        if (nx, ny) not in walls:
            self.goto(nx, ny)

    def go_down(self):
        nx = self.xcor()
        ny = self.ycor() - 24
        if (nx, ny) not in walls:
            self.goto(nx, ny)

    def go_left(self):
        nx = self.xcor() - 24
        ny = self.ycor()
        self.shape("warrior_left_24.gif")
        if (nx, ny) not in walls:
            self.goto(nx, ny)

    def go_right(self):
        nx = self.xcor() + 24
        ny = self.ycor()
        self.shape("warrior_right_24.gif")
        if (nx, ny) not in walls:
            self.goto(nx, ny)

    # Collision
    def its_collision(self, other):
        dx = self.xcor() - other.xcor()
        dy = self.ycor() - other.ycor()
        return math.sqrt(dx*dx + dy*dy) < 5

    # Hammer break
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
            print("Hammer used!")
        else:
            print("Nothing to break!")

# Ghost (enemy)
class Ghost(turtle.Turtle):
    def __init__(self, x, y):
        super().__init__()
        self.penup()
        self.speed(0)
        self.goto(x, y)
        self.shape("Ghost_24_00.gif")
        self.move_delay = 11
        self.direction = (24, 0)

    # Ghost fades in/out unless reveal power is on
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

    def random_move(self):
        if self.move_delay > 0:
            self.move_delay -= 1
            return

        self.move_delay = 11

        gx, gy = self.xcor(), self.ycor()
        dx, dy = self.direction

        # Try forward
        if (gx + dx, gy + dy) not in walls:
            self.goto(gx + dx, gy + dy)
            return

        directions = [(24,0), (-24,0), (0,24), (0,-24)]
        random.shuffle(directions)

        for ndx, ndy in directions:
            if (gx + ndx, gy + ndy) not in walls:
                self.direction = (ndx, ndy)
                self.goto(gx + ndx, gy + ndy)
                return


# Treasure item
class Treasure(turtle.Turtle):
    def __init__(self, x, y):
        super().__init__()
        self.shape("treasure_24.gif")
        self.penup()
        self.speed(0)
        self.gold = 100
        self.goto(x, y)

    def destroy(self):
        self.hideturtle()
        self.goto(2000, 2000)


# Hammer pickup
class Hammer(turtle.Turtle):
    def __init__(self, x, y):
        super().__init__()
        self.shape("hammer_24.gif")
        self.penup()
        self.speed(0)
        self.goto(x, y)

    def destroy(self):
        self.hideturtle()
        self.goto(2000, 2000)


# Shop Screen
def shop_screen(player):
    wn.clear()
    wn.bgcolor("black")

    title = turtle.Turtle()
    title.hideturtle()
    title.color("gold")
    title.penup()
    title.goto(0, 150)
    title.write("SHOP — Spend Your Gold!", align="center",
                font=("Arial", 32, "bold"))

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
    info.write(f"Current Gold: {player.gold}", align="center",
               font=("Arial", 20, "normal"))

    shop_choice = None

    def refresh_gold():
        info.clear()
        info.write(f"Current Gold: {player.gold}", align="center",
                   font=("Arial", 20, "normal"))

    def buy_hammer():
        if player.gold >= 50:
            player.gold -= 50
            player.hammer_uses += 1
            refresh_gold()

    def buy_reveal():
        if player.gold >= 75:
            player.gold -= 75
            player.power_reveal = True
            refresh_gold()

    def buy_stun():
        if player.gold >= 150:
            player.gold -= 150
            player.power_stun_timer = 150
            refresh_gold()

    def buy_slow():
        if player.gold >= 100:
            player.gold -= 100
            player.power_slow = True
            refresh_gold()

    def skip():
        nonlocal shop_choice
        shop_choice = True

    wn.listen()
    wn.onkey(buy_hammer, "1")
    wn.onkey(buy_reveal, "2")
    wn.onkey(buy_stun, "3")
    wn.onkey(buy_slow, "4")
    wn.onkey(skip, "s")
    wn.onkey(skip, "S")

    while shop_choice is None:
        wn.update()

    wn.clear()
    wn.bgcolor("black")


# Level loader (Fixes white background)
def load_level(level_number):
    wn.bgcolor("black")
    pen.clearstamps()

    global walls, treasures, hammers, ghosts
    walls = []
    treasures = []
    hammers = []
    ghosts = []

    setup_maze(levels[level_number])

    # Reveal ghost — instant apply
    if player.power_reveal:
        for g in ghosts:
            g.shape("Ghost_24_100.gif")


# Level Data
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
"X      PX X   X     X   X",
"X XXXXXX X XXXXXXX XXXXXX",
"X         X       X     X",
"XXXX X XXXXXXXXX XXX XXXX",
"X       XG        X    GX",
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
"XXXXXXXXXXXXXXXXXXXXXXXXX"
]

levels.append(level_1)
levels.append(level_2)
levels.append(level_3)

# Maze generation
def setup_maze(level):
    for y in range(len(level)):
        for x in range(len(level[y])):
            char = level[y][x]
            sx = -288 + (x * 24)
            sy = 288 - (y * 24)

            if char == "X":
                pen.goto(sx, sy)
                pen.shape("wall_24.gif")
                pen.stamp()
                walls.append((sx, sy))

            if char == "P":
                player.goto(sx, sy)

            if char == "T":
                treasures.append(Treasure(sx, sy))

            if char == "H":
                hammers.append(Hammer(sx, sy))

            if char == "G":
                ghosts.append(Ghost(sx, sy))

# RUN TITLE SCREEN → DETERMINE LEVEL
choice = title_screen()

if choice == "START_LEVEL_1":
    current_level = 1
elif choice == "START_LEVEL_2":
    current_level = 2
elif choice == "START_LEVEL_3":
    current_level = 3
else:
    current_level = 1

# Create game objects
pen = Pen()
player = Player()
walls = []


# Initial level load
load_level(current_level)

# Keyboard bindings
turtle.listen()
turtle.onkey(player.go_left, "Left")
turtle.onkey(player.go_right, "Right")
turtle.onkey(player.go_up, "Up")
turtle.onkey(player.go_down, "Down")
turtle.onkey(player.use_hammer, "space")

wn.tracer(0)


# Main Game Loop
while True:

    # Treasure pickup
    for t in treasures[:]:
        if player.its_collision(t):
            player.gold += t.gold
            print("Player Gold:", player.gold)
            t.destroy()
            treasures.remove(t)

    # Hammer pickup
    for h in hammers[:]:
        if player.its_collision(h):
            player.hammer_uses = 2
            print("Hammer acquired!")
            h.destroy()
            hammers.remove(h)

    # Ghost behavior
    for g in ghosts:

        if not player.power_reveal:
            g.update_opacity(player)

        if player.power_stun_timer > 0:
            continue

        if player.power_slow:
            g.move_delay = max(g.move_delay, 25)

        g.random_move()

        if player.its_collision(g) and player.power_stun_timer <= 0:
            print("YOU DIED")
            res = game_over_screen("YOU DIED")
            if res == "RESTART":
                os.execl(sys.executable, sys.executable, *sys.argv)
            else:
                quit()

    if player.power_stun_timer > 0:
        player.power_stun_timer -= 1

    if len(treasures) == 0:

        if current_level < len(levels) - 1:
            shop_screen(player)

            wn.clear()
            wn.bgcolor("black")

            current_level += 1

            player.power_reveal = False
            player.power_slow = False
            player.power_stun_timer = 0

            load_level(current_level)

        else:
            res = game_over_screen("YOU WIN THE GAME!")
            if res == "RESTART":
                os.execl(sys.executable, sys.executable, *sys.argv)
            break

    wn.update()

wn.mainloop()
