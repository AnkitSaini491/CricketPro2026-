
import pygame
import random
import math
import numpy as np
import pandas as pd
import os
import sys
from datetime import datetime

pygame.init()

# ============================================================
# CRICKET PRO 2026
# PART 3
# TWO INNINGS + AI + SCORECARD + PANDAS ANALYTICS
# ============================================================

WIDTH = 1200
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cricket Pro 2026")

clock = pygame.time.Clock()

# ============================================================
# COLORS
# ============================================================

BG = (8, 13, 24)
PANEL = (20, 29, 45)
PANEL2 = (30, 43, 65)

WHITE = (245, 245, 245)
GREY = (170, 180, 195)

GREEN = (30, 165, 90)
DARK_GREEN = (12, 90, 55)

BLUE = (45, 110, 220)
RED = (220, 55, 65)
GOLD = (245, 190, 50)

BROWN = (155, 95, 50)
BLACK = (5, 8, 15)

# ============================================================
# FONTS
# ============================================================

FONT_TITLE = pygame.font.SysFont("arial", 55, bold=True)
FONT_BIG = pygame.font.SysFont("arial", 40, bold=True)
FONT_MED = pygame.font.SysFont("arial", 29, bold=True)
FONT_SMALL = pygame.font.SysFont("arial", 21)
FONT_TINY = pygame.font.SysFont("arial", 17)

# ============================================================
# TEAMS
# ============================================================

teams = [
    {
        "name": "INDIA",
        "short": "IND",
        "color": BLUE,
        "players": [
            "Rohit Sharma",
            "Shubman Gill",
            "Virat Kohli",
            "Suryakumar Yadav",
            "Hardik Pandya",
            "Ravindra Jadeja",
            "Rishabh Pant",
            "Jasprit Bumrah",
            "Kuldeep Yadav",
            "Mohammed Siraj",
            "Arshdeep Singh"
        ]
    },

    {
        "name": "AUSTRALIA",
        "short": "AUS",
        "color": GOLD,
        "players": [
            "David Warner",
            "Travis Head",
            "Steve Smith",
            "Glenn Maxwell",
            "Mitchell Marsh",
            "Josh Inglis",
            "Pat Cummins",
            "Mitchell Starc",
            "Adam Zampa",
            "Josh Hazlewood",
            "Nathan Ellis"
        ]
    },

    {
        "name": "ENGLAND",
        "short": "ENG",
        "color": RED,
        "players": [
            "Jos Buttler",
            "Phil Salt",
            "Joe Root",
            "Harry Brook",
            "Liam Livingstone",
            "Ben Stokes",
            "Sam Curran",
            "Jofra Archer",
            "Adil Rashid",
            "Mark Wood",
            "Chris Woakes"
        ]
    },

    {
        "name": "PAKISTAN",
        "short": "PAK",
        "color": GREEN,
        "players": [
            "Babar Azam",
            "Mohammad Rizwan",
            "Fakhar Zaman",
            "Saim Ayub",
            "Iftikhar Ahmed",
            "Shadab Khan",
            "Shaheen Afridi",
            "Naseem Shah",
            "Haris Rauf",
            "Abrar Ahmed",
            "Hasan Ali"
        ]
    }
]

# ============================================================
# GAME STATES
# ============================================================

MENU = "menu"
TEAM_SELECT = "team_select"
TOSS = "toss"
MATCH = "match"
INNINGS_BREAK = "innings_break"
RESULT = "result"

game_state = MENU

# ============================================================
# MATCH VARIABLES
# ============================================================

selected_team = 0
opponent_team = 1

toss_winner = None

batting_team = 0
bowling_team = 1

innings = 1

TOTAL_OVERS = 2
MAX_WICKETS = 3

score = 0
wickets = 0
balls = 0

first_innings_score = None
target = None

# ============================================================
# BATSMEN
# ============================================================

striker = 0
non_striker = 1

batsman_runs = [0] * 11
batsman_balls = [0] * 11
batsman_out = [False] * 11

# ============================================================
# BOWLER
# ============================================================

current_bowler = 0

bowler_runs = 0
bowler_balls = 0
bowler_wickets = 0

# ============================================================
# BALL
# ============================================================

ball_x = 900
ball_y = 360

ball_start_x = 900
ball_start_y = 360

bat_x = 270
bat_y = 355

ball_speed = 8

delivery_type = "FAST"

ball_active = True

shot_active = False
shot_timer = 0

message = ""
message_timer = 0

# ============================================================
# RESULT
# ============================================================

result_text = ""

# ============================================================
# DATA DIRECTORY
# ============================================================

DATA_DIR = "data"

os.makedirs(
    DATA_DIR,
    exist_ok=True
)

MATCH_FILE = os.path.join(
    DATA_DIR,
    "matches.csv"
)

# ============================================================
# BUTTON
# ============================================================

class Button:

    def __init__(
        self,
        x,
        y,
        w,
        h,
        text_value,
        color
    ):

        self.rect = pygame.Rect(
            x,
            y,
            w,
            h
        )

        self.text_value = text_value
        self.color = color

    def draw(self):

        mouse = pygame.mouse.get_pos()

        color = self.color

        if self.rect.collidepoint(mouse):

            color = tuple(
                min(c + 25, 255)
                for c in color
            )

        pygame.draw.rect(
            screen,
            color,
            self.rect,
            border_radius=10
        )

        pygame.draw.rect(
            screen,
            WHITE,
            self.rect,
            2,
            border_radius=10
        )

        surface = FONT_SMALL.render(
            self.text_value,
            True,
            WHITE
        )

        screen.blit(
            surface,
            surface.get_rect(
                center=self.rect.center
            )
        )

    def clicked(self, event):

        return (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
            and self.rect.collidepoint(event.pos)
        )


# ============================================================
# TEXT
# ============================================================

def draw_text(
    value,
    font,
    color,
    x,
    y,
    center=False
):

    surface = font.render(
        value,
        True,
        color
    )

    rect = surface.get_rect()

    if center:

        rect.center = (
            x,
            y
        )

    else:

        rect.topleft = (
            x,
            y
        )

    screen.blit(
        surface,
        rect
    )


# ============================================================
# BACKGROUND
# ============================================================

def draw_background():

    screen.fill(BG)

    pygame.draw.rect(
        screen,
        PANEL,
        (0, 0, WIDTH, 85)
    )

    draw_text(
        "CRICKET PRO",
        FONT_MED,
        WHITE,
        25,
        25
    )

    draw_text(
        "2026",
        FONT_MED,
        GOLD,
        230,
        25
    )


# ============================================================
# MENU
# ============================================================

def draw_menu():

    draw_background()

    pygame.draw.rect(
        screen,
        PANEL,
        (250, 125, 700, 470),
        border_radius=25
    )

    draw_text(
        "CRICKET PRO",
        FONT_TITLE,
        WHITE,
        600,
        205,
        True
    )

    draw_text(
        "2-INNINGS CRICKET SIMULATOR",
        FONT_SMALL,
        GOLD,
        600,
        265,
        True
    )

    pygame.draw.circle(
        screen,
        RED,
        (600, 340),
        35
    )

    start = Button(
        400,
        410,
        400,
        60,
        "START MATCH",
        GREEN
    )

    quit_button = Button(
        400,
        490,
        400,
        60,
        "QUIT",
        RED
    )

    start.draw()
    quit_button.draw()

    return start, quit_button


# ============================================================
# TEAM SELECT
# ============================================================

def draw_team_select():

    draw_background()

    draw_text(
        "SELECT YOUR TEAM",
        FONT_BIG,
        WHITE,
        600,
        125,
        True
    )

    cards = []

    for i, team in enumerate(teams):

        x = 70 + i * 285

        rect = pygame.Rect(
            x,
            220,
            220,
            270
        )

        cards.append(rect)

        selected = i == selected_team

        card_color = PANEL2

        if selected:

            card_color = (
                35,
                65,
                105
            )

        pygame.draw.rect(
            screen,
            card_color,
            rect,
            border_radius=18
        )

        pygame.draw.rect(
            screen,
            team["color"],
            rect,
            4 if selected else 2,
            border_radius=18
        )

        pygame.draw.circle(
            screen,
            team["color"],
            (
                x + 110,
                285
            ),
            40
        )

        draw_text(
            team["short"],
            FONT_MED,
            WHITE,
            x + 110,
            285,
            True
        )

        draw_text(
            team["name"],
            FONT_MED,
            WHITE,
            x + 110,
            365,
            True
        )

        draw_text(
            "11 PLAYERS",
            FONT_SMALL,
            GREY,
            x + 110,
            415,
            True
        )

    continue_button = Button(
        450,
        550,
        300,
        55,
        "CONTINUE",
        GREEN
    )

    continue_button.draw()

    return cards, continue_button


# ============================================================
# TOSS
# ============================================================

def draw_toss():

    draw_background()

    draw_text(
        "MATCH TOSS",
        FONT_BIG,
        WHITE,
        600,
        130,
        True
    )

    player = teams[selected_team]

    opponent = teams[opponent_team]

    pygame.draw.rect(
        screen,
        PANEL,
        (100, 220, 400, 220),
        border_radius=20
    )

    pygame.draw.rect(
        screen,
        PANEL,
        (700, 220, 400, 220),
        border_radius=20
    )

    draw_text(
        player["name"],
        FONT_BIG,
        player["color"],
        300,
        300,
        True
    )

    draw_text(
        opponent["name"],
        FONT_BIG,
        opponent["color"],
        900,
        300,
        True
    )

    draw_text(
        "VS",
        FONT_BIG,
        WHITE,
        600,
        330,
        True
    )

    if toss_winner is None:

        button = Button(
            450,
            500,
            300,
            60,
            "TOSS COIN",
            GOLD
        )

        button.draw()

        return button

    winner = teams[toss_winner]

    draw_text(
        winner["name"] +
        " WON THE TOSS!",
        FONT_MED,
        GOLD,
        600,
        500,
        True
    )

    if toss_winner == selected_team:

        bat = Button(
            350,
            570,
            220,
            55,
            "BAT FIRST",
            GREEN
        )

        bowl = Button(
            630,
            570,
            220,
            55,
            "BOWL FIRST",
            BLUE
        )

        bat.draw()
        bowl.draw()

        return bat, bowl

    else:

        draw_text(
            "Opponent chose to BAT first",
            FONT_SMALL,
            GREY,
            600,
            575,
            True
        )

        continue_button = Button(
            450,
            620,
            300,
            45,
            "START MATCH",
            GREEN
        )

        continue_button.draw()

        return continue_button


# ============================================================
# RESET INNINGS
# ============================================================

def reset_innings():

    global score
    global wickets
    global balls

    global striker
    global non_striker

    global batsman_runs
    global batsman_balls
    global batsman_out

    global bowler_runs
    global bowler_balls
    global bowler_wickets

    score = 0
    wickets = 0
    balls = 0

    striker = 0
    non_striker = 1

    batsman_runs = [0] * 11
    batsman_balls = [0] * 11
    batsman_out = [False] * 11

    bowler_runs = 0
    bowler_balls = 0
    bowler_wickets = 0


# ============================================================
# START MATCH
# ============================================================

def start_match():

    global innings

    reset_innings()

    innings = 1

    reset_ball()

    global message
    global message_timer

    message = "FIRST INNINGS"
    message_timer = 120


# ============================================================
# START SECOND INNINGS
# ============================================================

def start_second_innings():

    global innings
    global batting_team
    global bowling_team
    global target

    innings = 2

    # Switch teams

    old_batting = batting_team

    batting_team = bowling_team

    bowling_team = old_batting

    target = first_innings_score + 1

    reset_innings()

    reset_ball()

    global message
    global message_timer

    message = (
        f"TARGET: {target}"
    )

    message_timer = 150


# ============================================================
# RESET BALL
# ============================================================

def reset_ball():

    global ball_x
    global ball_y
    global ball_active

    global delivery_type
    global ball_speed

    global shot_active
    global shot_timer

    ball_x = ball_start_x
    ball_y = ball_start_y

    ball_active = True

    shot_active = False
    shot_timer = 0

    delivery_type = random.choice(
        [
            "FAST",
            "MEDIUM",
            "SPIN"
        ]
    )

    if delivery_type == "FAST":

        ball_speed = 10

    elif delivery_type == "MEDIUM":

        ball_speed = 8

    else:

        ball_speed = 6


# ============================================================
# STADIUM
# ============================================================

def draw_stadium():

    screen.fill(
        (
            40,
            105,
            170
        )
    )

    # Stadium stand

    pygame.draw.rect(
        screen,
        (
            55,
            60,
            72
        ),
        (
            0,
            210,
            WIDTH,
            170
        )
    )

    # Crowd

    for x in range(
        10,
        WIDTH,
        35
    ):

        for y in range(
            225,
            365,
            30
        ):

            color = random.choice(
                [
                    RED,
                    BLUE,
                    WHITE,
                    GOLD,
                    GREEN
                ]
            )

            pygame.draw.circle(
                screen,
                color,
                (
                    x,
                    y
                ),
                7
            )

    # Field

    pygame.draw.ellipse(
        screen,
        DARK_GREEN,
        (
            50,
            310,
            1100,
            430
        )
    )

    pygame.draw.ellipse(
        screen,
        GREEN,
        (
            90,
            330,
            1020,
            390
        )
    )

    # Pitch

    pygame.draw.rect(
        screen,
        BROWN,
        (
            400,
            390,
            400,
            160
        )
    )

    pygame.draw.line(
        screen,
        WHITE,
        (
            425,
            390
        ),
        (
            425,
            550
        ),
        4
    )

    pygame.draw.line(
        screen,
        WHITE,
        (
            775,
            390
        ),
        (
            775,
            550
        ),
        4
    )


# ============================================================
# BATSMAN
# ============================================================

def draw_batsman():

    pygame.draw.circle(
        screen,
        (
            240,
            190,
            150
        ),
        (
            275,
            300
        ),
        22
    )

    pygame.draw.rect(
        screen,
        BLUE,
        (
            250,
            320,
            50,
            80
        )
    )

    pygame.draw.line(
        screen,
        BLACK,
        (
            260,
            400
        ),
        (
            245,
            455
        ),
        9
    )

    pygame.draw.line(
        screen,
        BLACK,
        (
            290,
            400
        ),
        (
            305,
            455
        ),
        9
    )


# ============================================================
# BAT
# ============================================================

def draw_bat():

    angle = -55

    if shot_active:

        angle = -5

    length = 105

    x2 = bat_x + math.cos(
        math.radians(angle)
    ) * length

    y2 = bat_y + math.sin(
        math.radians(angle)
    ) * length

    pygame.draw.line(
        screen,
        GOLD,
        (
            bat_x,
            bat_y
        ),
        (
            x2,
            y2
        ),
        14
    )


# ============================================================
# BALL
# ============================================================

def draw_ball():

    pygame.draw.circle(
        screen,
        RED,
        (
            int(ball_x),
            int(ball_y)
        ),
        10
    )


# ============================================================
# SCOREBOARD
# ============================================================

def draw_scoreboard():

    pygame.draw.rect(
        screen,
        BLACK,
        (
            0,
            0,
            WIDTH,
            100
        )
    )

    batting = teams[batting_team]

    draw_text(
        f"{batting['short']}  {score}/{wickets}",
        FONT_BIG,
        WHITE,
        25,
        18
    )

    over = balls // 6

    ball_number = balls % 6

    draw_text(
        f"OVERS {over}.{ball_number}/{TOTAL_OVERS}.0",
        FONT_SMALL,
        GREY,
        380,
        32
    )

    if innings == 2:

        draw_text(
            f"TARGET {target}",
            FONT_SMALL,
            GOLD,
            650,
            32
        )

    else:

        draw_text(
            "FIRST INNINGS",
            FONT_SMALL,
            GOLD,
            650,
            32
        )

    draw_text(
        f"INNINGS {innings}/2",
        FONT_SMALL,
        WHITE,
        930,
        32
    )


# ============================================================
# PLAYER INFO
# ============================================================

def draw_player_info():

    pygame.draw.rect(
        screen,
        PANEL,
        (
            20,
            520,
            1160,
            120
        ),
        border_radius=15
    )

    team = teams[batting_team]

    striker_name = team[
        "players"
    ][striker]

    non_name = team[
        "players"
    ][non_striker]

    draw_text(
        "STRIKER",
        FONT_TINY,
        GOLD,
        50,
        540
    )

    draw_text(
        striker_name,
        FONT_SMALL,
        WHITE,
        50,
        565
    )

    draw_text(
        f"{batsman_runs[striker]} "
        f"({batsman_balls[striker]})",
        FONT_SMALL,
        GREEN,
        300,
        565
    )

    draw_text(
        "NON-STRIKER",
        FONT_TINY,
        GOLD,
        520,
        540
    )

    draw_text(
        non_name,
        FONT_SMALL,
        WHITE,
        520,
        565
    )

    draw_text(
        f"{batsman_runs[non_striker]} "
        f"({batsman_balls[non_striker]})",
        FONT_SMALL,
        GREEN,
        770,
        565
    )

    draw_text(
        "SPACE",
        FONT_SMALL,
        GOLD,
        1010,
        545
    )

    draw_text(
        "SHOT",
        FONT_SMALL,
        WHITE,
        1015,
        575
    )


# ============================================================
# MESSAGE
# ============================================================

def draw_message():

    if message_timer > 0:

        draw_text(
            message,
            FONT_BIG,
            GOLD,
            600,
            155,
            True
        )


# ============================================================
# BATSMAN OUT
# ============================================================

def new_batsman():

    global striker

    # Find next available player

    for i in range(
        2,
        11
    ):

        if not batsman_out[i]:

            striker = i

            return


# ============================================================
# SHOT
# ============================================================

def play_shot():

    global score
    global wickets
    global balls

    global striker
    global non_striker

    global bowler_runs
    global bowler_balls
    global bowler_wickets

    global message
    global message_timer

    global shot_active
    global shot_timer

    # NumPy distance

    distance = np.linalg.norm(
        np.array(
            [
                ball_x,
                ball_y
            ]
        )
        -
        np.array(
            [
                bat_x,
                bat_y
            ]
        )
    )

    batsman_balls[striker] += 1

    balls += 1

    bowler_balls += 1

    shot_active = True

    shot_timer = 15

    runs = 0

    # =========================================
    # GOOD TIMING
    # =========================================

    if distance < 60:

        timing = random.randint(
            1,
            100
        )

        if timing <= 12:

            runs = 6

            message = "SIX! 🔥"

        elif timing <= 30:

            runs = 4

            message = "FOUR! 🏏"

        elif timing <= 48:

            runs = 3

            message = "THREE RUNS"

        elif timing <= 68:

            runs = 2

            message = "TWO RUNS"

        elif timing <= 88:

            runs = 1

            message = "ONE RUN"

        else:

            wickets += 1

            bowler_wickets += 1

            batsman_out[striker] = True

            message = "CAUGHT! ❌"

            new_batsman()

    # =========================================
    # POOR TIMING
    # =========================================

    elif distance < 110:

        outcome = random.randint(
            1,
            100
        )

        if outcome < 65:

            runs = random.choice(
                [
                    0,
                    1,
                    2
                ]
            )

            message = (
                f"{runs} RUN"
                if runs
                else "DOT BALL"
            )

        else:

            wickets += 1

            bowler_wickets += 1

            batsman_out[striker] = True

            message = "WICKET! ❌"

            new_batsman()

    # =========================================
    # MISSED
    # =========================================

    else:

        wickets += 1

        bowler_wickets += 1

        batsman_out[striker] = True

        message = "BOWLED! ❌"

        new_batsman()

    # Add runs

    score += runs

    bowler_runs += runs

    batsman_runs[striker] += runs

    # Strike rotation

    if runs % 2 == 1:

        striker, non_striker = (
            non_striker,
            striker
        )

    message_timer = 100

    # =========================================
    # CHECK INNINGS
    # =========================================

    if wickets >= MAX_WICKETS:

        finish_innings()

        return

    if innings == 2:

        if score >= target:

            finish_match()

            return

    if balls >= TOTAL_OVERS * 6:

        finish_innings()

        return

    reset_ball()


# ============================================================
# BALL UPDATE
# ============================================================

def update_ball():

    global ball_x
    global ball_y

    global balls
    global wickets

    global bowler_balls
    global bowler_wickets

    global message
    global message_timer

    ball_x -= ball_speed

    # NumPy-inspired movement

    if delivery_type == "SPIN":

        ball_y += math.sin(
            ball_x / 30
        ) * 2

    elif delivery_type == "MEDIUM":

        ball_y += math.sin(
            ball_x / 60
        )

    # Missed ball

    if ball_x < 190:

        balls += 1

        bowler_balls += 1

        batsman_balls[striker] += 1

        # Chance of wicket

        if random.randint(
            1,
            100
        ) < 20:

            wickets += 1

            bowler_wickets += 1

            batsman_out[striker] = True

            message = "MISSED - WICKET!"

            new_batsman()

        else:

            message = "DOT BALL"

        message_timer = 100

        if wickets >= MAX_WICKETS:

            finish_innings()

        elif (
            innings == 2
            and score >= target
        ):

            finish_match()

        elif balls >= TOTAL_OVERS * 6:

            finish_innings()

        else:

            reset_ball()


# ============================================================
# AI INNINGS
# ============================================================

def ai_ball():

    global score
    global wickets
    global balls

    global striker
    global non_striker

    global message
    global message_timer

    global bowler_balls
    global bowler_runs
    global bowler_wickets

    # AI shot probability

    decision = random.randint(
        1,
        100
    )

    batsman_balls[striker] += 1

    balls += 1

    bowler_balls += 1

    if decision <= 8:

        runs = 6

        message = "AI SIX!"

    elif decision <= 22:

        runs = 4

        message = "AI FOUR!"

    elif decision <= 38:

        runs = 2

        message = "AI 2 RUNS"

    elif decision <= 55:

        runs = 1

        message = "AI 1 RUN"

    elif decision <= 72:

        runs = 0

        message = "DOT BALL"

    else:

        wickets += 1

        bowler_wickets += 1

        batsman_out[striker] = True

        message = "AI WICKET!"

        new_batsman()

        runs = 0

    score += runs

    bowler_runs += runs

    batsman_runs[striker] += runs

    if runs % 2 == 1:

        striker, non_striker = (
            non_striker,
            striker
        )

    message_timer = 90

    # End checks

    if wickets >= MAX_WICKETS:

        finish_innings()

    elif (
        innings == 2
        and score >= target
    ):

        finish_match()

    elif balls >= TOTAL_OVERS * 6:

        finish_innings()


# ============================================================
# FINISH INNINGS
# ============================================================

def finish_innings():

    global first_innings_score
    global game_state

    if innings == 1:

        first_innings_score = score

        game_state = INNINGS_BREAK

    else:

        finish_match()


# ============================================================
# FINISH MATCH
# ============================================================

def finish_match():

    global game_state
    global result_text

    if innings == 2:

        if score >= target:

            result_text = (
                teams[batting_team]["name"]
                +
                " WON BY "
                +
                str(
                    MAX_WICKETS - wickets
                )
                +
                " WICKETS!"
            )

        else:

            result_text = (
                teams[bowling_team]["name"]
                +
                " WON BY "
                +
                str(
                    target - 1 - score
                )
                +
                " RUNS!"
            )

    else:

        result_text = "MATCH FINISHED"

    save_match()

    game_state = RESULT


# ============================================================
# INNINGS BREAK
# ============================================================

def draw_innings_break():

    screen.fill(BG)

    pygame.draw.rect(
        screen,
        PANEL,
        (
            200,
            120,
            800,
            450
        ),
        border_radius=25
    )

    draw_text(
        "INNINGS BREAK",
        FONT_TITLE,
        GOLD,
        600,
        190,
        True
    )

    draw_text(
        teams[batting_team]["name"],
        FONT_BIG,
        teams[batting_team]["color"],
        600,
        270,
        True
    )

    draw_text(
        f"{first_innings_score}/{wickets}",
        FONT_TITLE,
        WHITE,
        600,
        335,
        True
    )

    draw_text(
        f"TARGET: {first_innings_score + 1}",
        FONT_BIG,
        GREEN,
        600,
        405,
        True
    )

    start = Button(
        400,
        480,
        400,
        60,
        "START 2ND INNINGS",
        GREEN
    )

    start.draw()

    return start


# ============================================================
# SCORECARD
# ============================================================

def draw_scorecard():

    draw_background()

    draw_text(
        "MATCH SCORECARD",
        FONT_BIG,
        GOLD,
        600,
        120,
        True
    )

    team1 = teams[
        selected_team
    ]

    team2 = teams[
        opponent_team
    ]

    draw_text(
        team1["name"],
        FONT_MED,
        team1["color"],
        220,
        190,
        True
    )

    draw_text(
        team2["name"],
        FONT_MED,
        team2["color"],
        980,
        190,
        True
    )

    draw_text(
        f"1ST INNINGS: "
        f"{first_innings_score}",
        FONT_BIG,
        WHITE,
        220,
        250,
        True
    )

    draw_text(
        f"2ND INNINGS: "
        f"{score}",
        FONT_BIG,
        WHITE,
        980,
        250,
        True
    )

    draw_text(
        result_text,
        FONT_BIG,
        GREEN,
        600,
        340,
        True
    )

    draw_text(
        "MATCH STATISTICS",
        FONT_MED,
        GOLD,
        600,
        410,
        True
    )

    draw_text(
        f"Total Balls: {balls}",
        FONT_SMALL,
        WHITE,
        600,
        455,
        True
    )

    draw_text(
        f"Wickets: {wickets}",
        FONT_SMALL,
        WHITE,
        600,
        490,
        True
    )

    restart = Button(
        400,
        550,
        400,
        55,
        "PLAY AGAIN",
        GREEN
    )

    restart.draw()

    return restart


# ============================================================
# SAVE MATCH USING PANDAS
# ============================================================

def save_match():

    data = {
        "date": [
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        ],

        "team1": [
            teams[selected_team]["name"]
        ],

        "team2": [
            teams[opponent_team]["name"]
        ],

        "innings1_score": [
            first_innings_score
        ],

        "innings2_score": [
            score
        ],

        "result": [
            result_text
        ],

        "balls": [
            balls
        ],

        "wickets": [
            wickets
        ]
    }

    new_df = pd.DataFrame(data)

    if os.path.exists(MATCH_FILE):

        old_df = pd.read_csv(
            MATCH_FILE
        )

        final_df = pd.concat(
            [
                old_df,
                new_df
            ],
            ignore_index=True
        )

    else:

        final_df = new_df

    final_df.to_csv(
        MATCH_FILE,
        index=False
    )


# ============================================================
# MATCH ANALYTICS
# ============================================================

def show_analytics():

    if not os.path.exists(
        MATCH_FILE
    ):

        return

    df = pd.read_csv(
        MATCH_FILE
    )

    print("\n==============================")
    print("CRICKET PRO ANALYTICS")
    print("==============================")

    print(
        "\nTotal Matches:",
        len(df)
    )

    print(
        "Highest First Innings:",
        df["innings1_score"].max()
    )

    print(
        "Highest Chase:",
        df["innings2_score"].max()
    )

    print(
        "Average First Innings:",
        round(
            df["innings1_score"].mean(),
            2
        )
    )

    print(
        "\nMatch History:"
    )

    print(
        df.tail(10).to_string(
            index=False
        )
    )


# ============================================================
# MATCH SCREEN
# ============================================================

def draw_match():

    draw_stadium()

    draw_scoreboard()

    draw_batsman()

    draw_bat()

    if ball_active:

        pygame.draw.circle(
            screen,
            RED,
            (
                int(ball_x),
                int(ball_y)
            ),
            10
        )

    draw_player_info()

    draw_message()

    draw_text(
        f"Bowling: {delivery_type}",
        FONT_SMALL,
        WHITE,
        25,
        115
    )


# ============================================================
# MAIN LOOP
# ============================================================

running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        # ==================================================
        # MENU
        # ==================================================

        if game_state == MENU:

            start, quit_button = draw_menu()

            if start.clicked(event):

                game_state = TEAM_SELECT

            if quit_button.clicked(event):

                running = False

        # ==================================================
        # TEAM SELECT
        # ==================================================

        elif game_state == TEAM_SELECT:

            cards, continue_button = draw_team_select()

            if event.type == pygame.MOUSEBUTTONDOWN:

                for i, card in enumerate(cards):

                    if card.collidepoint(
                        event.pos
                    ):

                        selected_team = i

            if continue_button.clicked(event):

                available = [
                    i
                    for i in range(
                        len(teams)
                    )
                    if i != selected_team
                ]

                opponent_team = random.choice(
                    available
                )

                toss_winner = None

                game_state = TOSS

        # ==================================================
        # TOSS
        # ==================================================

        elif game_state == TOSS:

            ui = draw_toss()

            if toss_winner is None:

                if ui.clicked(event):

                    toss_winner = random.choice(
                        [
                            selected_team,
                            opponent_team
                        ]
                    )

            else:

                if toss_winner == selected_team:

                    bat_button, bowl_button = ui

                    if bat_button.clicked(event):

                        batting_team = selected_team

                        bowling_team = opponent_team

                        start_match()

                        game_state = MATCH

                    if bowl_button.clicked(event):

                        batting_team = opponent_team

                        bowling_team = selected_team

                        start_match()

                        game_state = MATCH

                else:

                    continue_button = ui

                    if continue_button.clicked(event):

                        batting_team = opponent_team

                        bowling_team = selected_team

                        start_match()

                        game_state = MATCH

        # ==================================================
        # MATCH
        # ==================================================

        elif game_state == MATCH:

            # If player is batting
            if batting_team == selected_team:

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_SPACE:

                        if ball_active:

                            play_shot()

                    if event.key == pygame.K_ESCAPE:

                        game_state = MENU

            # AI batting
            else:

                pass

        # ==================================================
        # INNINGS BREAK
        # ==================================================

        elif game_state == INNINGS_BREAK:

            start_button = draw_innings_break()

            if start_button.clicked(event):

                start_second_innings()

                game_state = MATCH

        # ==================================================
        # RESULT
        # ==================================================

        elif game_state == RESULT:

            restart = draw_scorecard()

            if restart.clicked(event):

                show_analytics()

                game_state = TEAM_SELECT

    # ======================================================
    # MATCH UPDATE
    # ======================================================

    if game_state == MATCH:

        # AI batting

        if batting_team != selected_team:

            if balls < TOTAL_OVERS * 6:

                # Slow AI delivery
                if random.randint(
                    1,
                    30
                ) == 1:

                    ai_ball()

        else:

            update_ball()

        if message_timer > 0:

            message_timer -= 1

        if shot_timer > 0:

            shot_timer -= 1

        else:

            shot_active = False

    # ======================================================
    # DRAW
    # ======================================================

    if game_state == MENU:

        draw_menu()

    elif game_state == TEAM_SELECT:

        draw_team_select()

    elif game_state == TOSS:

        draw_toss()

    elif game_state == MATCH:

        draw_match()

    elif game_state == INNINGS_BREAK:

        draw_innings_break()

    elif game_state == RESULT:

        draw_scorecard()

    pygame.display.flip()


pygame.quit()
sys.exit()
