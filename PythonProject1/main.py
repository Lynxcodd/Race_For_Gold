import pygame
import random
from PIL import Image, ImageSequence

#You can run this program using pycharm and download additional python extensions using terminal

# Initialize pygame
pygame.init()

# Window dimensions
HEIGHT = 650
WIDTH = 1200

# Create the window
screen = pygame.display.set_mode((WIDTH, HEIGHT))

# Window title
pygame.display.set_caption("Race for Gold")

# Load background
backgrounds = [
    pygame.transform.scale(pygame.image.load("img/Start.png"), (1200, 500)),
    pygame.transform.scale(pygame.image.load("img/Desert.png"), (1200, 500)),
    pygame.transform.scale(pygame.image.load("img/Japan.png"), (1200, 500)),
    pygame.transform.scale(pygame.image.load("img/Ruins.png"), (1200, 500)),
    pygame.transform.scale(pygame.image.load("img/finish.png"), (1200, 500))
]

current_scene = 0

# ICON
icon = pygame.image.load("img/Icon.png")
pygame.display.set_icon(icon)

# Panels
panel1 = pygame.Rect(0, 500, 200, 150)
panel2 = pygame.Rect(200, 500, 200, 150)
panel3 = pygame.Rect(400, 500, 200, 150)
panel4 = pygame.Rect(600, 500, 200, 150)

# START and RESET buttons
button1 = pygame.Rect(800, 510, 200, 120)
button2 = pygame.Rect(1000, 510, 200, 120)

# Number values
number1 = 0
number2 = 0
number3 = 0
number4 = 0

# Selected horses
bet1 = False
bet2 = False
bet3 = False
bet4 = False

# Horse 1 stepper
minus_button1 = pygame.Rect(20, 570, 40, 40)
plus_button1 = pygame.Rect(140, 570, 40, 40)

# Horse 2 stepper
minus_button2 = pygame.Rect(220, 570, 40, 40)
plus_button2 = pygame.Rect(340, 570, 40, 40)

# Horse 3 stepper
minus_button3 = pygame.Rect(420, 570, 40, 40)
plus_button3 = pygame.Rect(540, 570, 40, 40)

# Horse 4 stepper
minus_button4 = pygame.Rect(620, 570, 40, 40)
plus_button4 = pygame.Rect(740, 570, 40, 40)

# Fonts
font = pygame.font.Font("font/PressStart2P-Regular.ttf", 30)
font_H = pygame.font.Font("font/PressStart2P-Regular.ttf", 20)
font_number = pygame.font.Font(None, 40)

# Bet button positioning
bet_button1 = pygame.Rect(20, 615, 160, 30)
bet_button2 = pygame.Rect(220, 615, 160, 30)
bet_button3 = pygame.Rect(420, 615, 160, 30)
bet_button4 = pygame.Rect(620, 615, 160, 30)

# Coin image
coin_img = pygame.image.load("img/coin.png")
coin_img = pygame.transform.scale(coin_img, (40, 40))

# COIN PANEL
coin_panel = pygame.Rect(1000, 10, 190, 60)

# COIN TEXT
font_coin = pygame.font.Font("font/PressStart2P-Regular.ttf", 25)
coin = 10

# BETTING VARIABLES
round_cost = 0
round_finished = False

message = "CHOOSE YOUR HORSE"
message_color = (255, 255, 255)


# FUNCTION TO LOAD GIF FRAMES
def load_gif(path, size):

    gif = Image.open(path)
    frames = []

    for frame in ImageSequence.Iterator(gif):

        frame = frame.convert("RGBA")
        frame = frame.resize(size)

        pygame_frame = pygame.image.fromstring(
            frame.tobytes(),
            frame.size,
            "RGBA"
        ).convert_alpha()

        frames.append(pygame_frame)

    return frames


# LOAD HORSE GIFS
horse_1_frames = load_gif("img/horse1_blue.gif", (80, 60))
horse_2_frames = load_gif("img/horse2_red.gif", (80, 60))
horse_3_frames = load_gif("img/horse3_green.gif", (80, 60))
horse_4_frames = load_gif("img/horse4_yellow.gif", (80, 60))

# Starting positions
horse1_x = 20
horse2_x = 20
horse3_x = 20
horse4_x = 20

# Race control
race_started = False

# Random horse speeds
horse1_speed = 0
horse2_speed = 0
horse3_speed = 0
horse4_speed = 0

last_speed_change = 0
clock = pygame.time.Clock()

# BACKGROUND MOVEMENT
background_x = 0
background_speed = 2.5

# HORSE RACE DISTANCE
horse1_distance = 0
horse2_distance = 0
horse3_distance = 0
horse4_distance = 0

winner = None
race_finished = False

finish_line = pygame.Rect(900, 200, 5, 300)

# Main game loop
running = True

while running:

    current_time = pygame.time.get_ticks()

    # EVENT HANDLING
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                # Only allow betting before race
                if not race_started and not race_finished:

                    # Horse 1
                    if plus_button1.collidepoint(event.pos):
                        if number1 + number2 + number3 + number4 < coin:
                            number1 += 1

                    if minus_button1.collidepoint(event.pos):
                        number1 = max(0, number1 - 1)

                    # Horse 2
                    if plus_button2.collidepoint(event.pos):
                        if number1 + number2 + number3 + number4 < coin:
                            number2 += 1

                    if minus_button2.collidepoint(event.pos):
                        number2 = max(0, number2 - 1)

                    # Horse 3
                    if plus_button3.collidepoint(event.pos):
                        if number1 + number2 + number3 + number4 < coin:
                            number3 += 1

                    if minus_button3.collidepoint(event.pos):
                        number3 = max(0, number3 - 1)

                    # Horse 4
                    if plus_button4.collidepoint(event.pos):
                        if number1 + number2 + number3 + number4 < coin:
                            number4 += 1

                    if minus_button4.collidepoint(event.pos):
                        number4 = max(0, number4 - 1)

                    # BET BUTTONS
                    if bet_button1.collidepoint(event.pos):
                        bet1 = not bet1

                    if bet_button2.collidepoint(event.pos):
                        bet2 = not bet2

                    if bet_button3.collidepoint(event.pos):
                        bet3 = not bet3

                    if bet_button4.collidepoint(event.pos):
                        bet4 = not bet4

                # START BUTTON
                if button2.collidepoint(event.pos) and not race_started and not race_finished:

                    total_bet = 0

                    if bet1:
                        total_bet += number1

                    if bet2:
                        total_bet += number2

                    if bet3:
                        total_bet += number3

                    if bet4:
                        total_bet += number4

                    if total_bet <= 0:

                        message = "SELECT A HORSE AND AMOUNT"
                        message_color = (255, 255, 0)

                    elif total_bet > coin:

                        message = "NOT ENOUGH COINS"
                        message_color = (255, 0, 0)

                    else:

                        # Deduct selected virtual coins
                        coin -= total_bet
                        round_cost = total_bet
                        round_finished = False

                        race_started = True

                        # Starting speeds
                        horse1_speed = random.uniform(1.5, 4.0)
                        horse2_speed = random.uniform(1.5, 4.0)
                        horse3_speed = random.uniform(1.5, 4.0)
                        horse4_speed = random.uniform(1.5, 4.0)

                        last_speed_change = current_time

                        message = "RACE STARTED!"
                        message_color = (0, 255, 0)

                # RESET BUTTON
                if button1.collidepoint(event.pos):

                    # Refund only if the race was cancelled
                    if race_started and not round_finished:
                        coin += round_cost

                    race_started = False

                    horse1_x = 20
                    horse2_x = 20
                    horse3_x = 20
                    horse4_x = 20

                    current_scene = 0
                    last_speed_change = 0

                    horse1_speed = 0
                    horse2_speed = 0
                    horse3_speed = 0
                    horse4_speed = 0

                    background_x = 0

                    horse1_distance = 0
                    horse2_distance = 0
                    horse3_distance = 0
                    horse4_distance = 0

                    number1 = 0
                    number2 = 0
                    number3 = 0
                    number4 = 0

                    bet1 = False
                    bet2 = False
                    bet3 = False
                    bet4 = False

                    round_cost = 0
                    round_finished = False

                    winner = None
                    race_finished = False

                    message = "CHOOSE YOUR HORSE"
                    message_color = (255, 255, 255)

    # BACKGROUND
    screen.fill((30, 30, 30))

    screen.blit(backgrounds[current_scene], (background_x, 0))

    if current_scene + 1 < len(backgrounds):
        screen.blit(
            backgrounds[current_scene + 1],
            (background_x + 1200, 0)
        )

    # HORSE ANIMATION
    if race_started and not race_finished:

        animation_speed = 70

        frame_number = current_time // animation_speed

        horse_1_frame = frame_number % len(horse_1_frames)
        horse_2_frame = frame_number % len(horse_2_frames)
        horse_3_frame = frame_number % len(horse_3_frames)
        horse_4_frame = frame_number % len(horse_4_frames)

    else:

        horse_1_frame = 0
        horse_2_frame = 0
        horse_3_frame = 0
        horse_4_frame = 0

    # HORSE MOVEMENT
    if race_started and not race_finished:

        # CHANGE SPEED EVERY 1.5 SECONDS
        if current_time - last_speed_change >= 1500:

            if current_scene < len(backgrounds) - 1:

                horse1_speed = random.uniform(1.2, 4.5)
                horse2_speed = random.uniform(1.2, 4.5)
                horse3_speed = random.uniform(1.2, 4.5)
                horse4_speed = random.uniform(1.2, 4.5)

            else:

                horse1_speed = random.uniform(3.0, 6.0)
                horse2_speed = random.uniform(3.0, 6.0)
                horse3_speed = random.uniform(3.0, 6.0)
                horse4_speed = random.uniform(3.0, 6.0)

            last_speed_change = current_time

        # UPDATE RACE DISTANCE
        horse1_distance += horse1_speed
        horse2_distance += horse2_speed
        horse3_distance += horse3_speed
        horse4_distance += horse4_speed

        # MOVE BACKGROUND AND HORSES WHILE CRUISING
        if current_scene < len(backgrounds) - 1:

            background_x -= background_speed

            # Horses move against the scrolling background.
            # This lets them overtake each other without leaving the screen.
            horse1_x += horse1_speed - background_speed
            horse2_x += horse2_speed - background_speed
            horse3_x += horse3_speed - background_speed
            horse4_x += horse4_speed - background_speed

            # Keep horses inside the racing area
            horse1_x = max(20, min(650, horse1_x))
            horse2_x = max(20, min(650, horse2_x))
            horse3_x = max(20, min(650, horse3_x))
            horse4_x = max(20, min(650, horse4_x))

            if background_x <= -1200:

                background_x = 0
                current_scene += 1

        # FINAL SCENE
        else:

            horse1_x += horse1_speed
            horse2_x += horse2_speed
            horse3_x += horse3_speed
            horse4_x += horse4_speed

    # DRAW HORSES
    screen.blit(horse_1_frames[horse_1_frame], (horse1_x, 285))
    screen.blit(horse_2_frames[horse_2_frame], (horse2_x, 315))
    screen.blit(horse_3_frames[horse_3_frame], (horse3_x, 345))
    screen.blit(horse_4_frames[horse_4_frame], (horse4_x, 375))

    # WINNER DETECTION
    if race_started and not race_finished:

        if current_scene == len(backgrounds) - 1:

            horse1_rect = pygame.Rect(horse1_x, 285, 80, 60)
            horse2_rect = pygame.Rect(horse2_x, 315, 80, 60)
            horse3_rect = pygame.Rect(horse3_x, 345, 80, 60)
            horse4_rect = pygame.Rect(horse4_x, 375, 80, 60)

            finishers = [
                (horse1_rect.right, "HORSE 1"),
                (horse2_rect.right, "HORSE 2"),
                (horse3_rect.right, "HORSE 3"),
                (horse4_rect.right, "HORSE 4")
            ]

            crossed = [
                horse for horse in finishers
                if horse[0] >= finish_line.left
            ]

            if crossed:

                winner = max(
                    crossed,
                    key=lambda horse: horse[0]
                )[1]

                race_finished = True
                race_started = False

                # CHECK VIRTUAL COIN RESULT
                reward = 0

                if winner == "HORSE 1" and bet1:
                    reward = number1 * 2

                elif winner == "HORSE 2" and bet2:
                    reward = number2 * 2

                elif winner == "HORSE 3" and bet3:
                    reward = number3 * 2

                elif winner == "HORSE 4" and bet4:
                    reward = number4 * 2

                coin += reward
                round_finished = True

                if reward > 0:

                    message = "YOU WON +" + str(reward)
                    message_color = (0, 255, 0)

                else:

                    message = "WRONG HORSE!"
                    message_color = (255, 0, 0)

                print("WINNER:", winner)
                print("REWARD:", reward)
                print("COINS:", coin)

    # DISPLAY WINNER
    if winner is not None:

        winner_text = font_H.render(
            winner + " WINS!",
            True,
            (255, 255, 255)
        )

        screen.blit(
            winner_text,
            winner_text.get_rect(center=(600, 50))
        )

    # DISPLAY STATUS
    status_text = font_H.render(
        message,
        True,
        message_color
    )

    screen.blit(
        status_text,
        status_text.get_rect(center=(600, 100))
    )

    # DRAW COIN PANEL
    pygame.draw.rect(
        screen,
        (40, 40, 40),
        coin_panel,
        border_radius=15
    )

    pygame.draw.rect(
        screen,
        (255, 215, 0),
        coin_panel,
        3,
        border_radius=15
    )

    # DISPLAY COIN TEXT
    coin_number = font_coin.render(
        str(coin),
        True,
        (255, 255, 255)
    )

    screen.blit(
        coin_number,
        coin_number.get_rect(center=(1120, 40))
    )

    # COIN IMAGE
    screen.blit(coin_img, (1010, 20))

    # DRAW PANELS
    pygame.draw.rect(screen, (0, 0, 255), panel1, 2, border_radius=5)
    pygame.draw.rect(screen, (255, 0, 0), panel2, 2, border_radius=5)
    pygame.draw.rect(screen, (0, 255, 0), panel3, 2, border_radius=5)
    pygame.draw.rect(screen, (255, 255, 0), panel4, 2, border_radius=5)

    # BET BUTTONS
    if bet1:
        pygame.draw.rect(screen, (0, 200, 0), bet_button1, border_radius=5)
    else:
        pygame.draw.rect(screen, (255, 165, 0), bet_button1, border_radius=5)

    if bet2:
        pygame.draw.rect(screen, (0, 200, 0), bet_button2, border_radius=5)
    else:
        pygame.draw.rect(screen, (255, 165, 0), bet_button2, border_radius=5)

    if bet3:
        pygame.draw.rect(screen, (0, 200, 0), bet_button3, border_radius=5)
    else:
        pygame.draw.rect(screen, (255, 165, 0), bet_button3, border_radius=5)

    if bet4:
        pygame.draw.rect(screen, (0, 200, 0), bet_button4, border_radius=5)
    else:
        pygame.draw.rect(screen, (255, 165, 0), bet_button4, border_radius=5)

    # BUTTON TEXT
    BET1 = font_H.render("BET" if not bet1 else "SELECTED", True, (0, 0, 0))
    BET2 = font_H.render("BET" if not bet2 else "SELECTED", True, (0, 0, 0))
    BET3 = font_H.render("BET" if not bet3 else "SELECTED", True, (0, 0, 0))
    BET4 = font_H.render("BET" if not bet4 else "SELECTED", True, (0, 0, 0))

    # BUTTON TEXT CENTERED
    screen.blit(BET1, BET1.get_rect(center=bet_button1.center))
    screen.blit(BET2, BET2.get_rect(center=bet_button2.center))
    screen.blit(BET3, BET3.get_rect(center=bet_button3.center))
    screen.blit(BET4, BET4.get_rect(center=bet_button4.center))

    # START AND RESET BUTTONS
    pygame.draw.rect(screen, (255, 0, 0), button1, border_radius=20)
    pygame.draw.rect(screen, (255, 255, 0), button2, border_radius=20)

    # START AND RESET TEXT
    START = font.render("START", True, (0, 0, 0))
    RESET = font.render("RESET", True, (0, 0, 0))

    text_rect = START.get_rect(center=button2.center)
    text_rect1 = RESET.get_rect(center=button1.center)

    screen.blit(START, text_rect)
    screen.blit(RESET, text_rect1)

    # HORSE 1 PANEL
    P1 = font_H.render("HORSE 1", True, (0, 0, 255))
    text_rect_p1 = P1.get_rect(
        centerx=panel1.centerx,
        top=panel1.top + 15
    )
    screen.blit(P1, text_rect_p1)

    # HORSE 2 PANEL
    P2 = font_H.render("HORSE 2", True, (255, 0, 0))
    text_rect_p2 = P2.get_rect(
        centerx=panel2.centerx,
        top=panel2.top + 15
    )
    screen.blit(P2, text_rect_p2)

    # HORSE 3 PANEL
    P3 = font_H.render("HORSE 3", True, (0, 255, 0))
    text_rect_p3 = P3.get_rect(
        centerx=panel3.centerx,
        top=panel3.top + 15
    )
    screen.blit(P3, text_rect_p3)

    # HORSE 4 PANEL
    P4 = font_H.render("HORSE 4", True, (255, 255, 0))
    text_rect_p4 = P4.get_rect(
        centerx=panel4.centerx,
        top=panel4.top + 15
    )
    screen.blit(P4, text_rect_p4)

    # HORSE 1 STEPPER
    pygame.draw.rect(screen, (200, 50, 50), minus_button1, border_radius=5)
    pygame.draw.rect(screen, (50, 180, 50), plus_button1, border_radius=5)

    minus_text1 = font_number.render("-", True, (255, 255, 255))
    plus_text1 = font_number.render("+", True, (255, 255, 255))

    screen.blit(minus_text1, minus_text1.get_rect(center=minus_button1.center))
    screen.blit(plus_text1, plus_text1.get_rect(center=plus_button1.center))

    number_text1 = font_number.render(str(number1), True, (255, 255, 255))
    screen.blit(number_text1, number_text1.get_rect(center=(100, 590)))

    # HORSE 2 STEPPER
    pygame.draw.rect(screen, (200, 50, 50), minus_button2, border_radius=5)
    pygame.draw.rect(screen, (50, 180, 50), plus_button2, border_radius=5)

    minus_text2 = font_number.render("-", True, (255, 255, 255))
    plus_text2 = font_number.render("+", True, (255, 255, 255))

    screen.blit(minus_text2, minus_text2.get_rect(center=minus_button2.center))
    screen.blit(plus_text2, plus_text2.get_rect(center=plus_button2.center))

    number_text2 = font_number.render(str(number2), True, (255, 255, 255))
    screen.blit(number_text2, number_text2.get_rect(center=(300, 590)))

    # HORSE 3 STEPPER
    pygame.draw.rect(screen, (200, 50, 50), minus_button3, border_radius=5)
    pygame.draw.rect(screen, (50, 180, 50), plus_button3, border_radius=5)

    minus_text3 = font_number.render("-", True, (255, 255, 255))
    plus_text3 = font_number.render("+", True, (255, 255, 255))

    screen.blit(minus_text3, minus_text3.get_rect(center=minus_button3.center))
    screen.blit(plus_text3, plus_text3.get_rect(center=plus_button3.center))

    number_text3 = font_number.render(str(number3), True, (255, 255, 255))
    screen.blit(number_text3, number_text3.get_rect(center=(500, 590)))

    # HORSE 4 STEPPER
    pygame.draw.rect(screen, (200, 50, 50), minus_button4, border_radius=5)
    pygame.draw.rect(screen, (50, 180, 50), plus_button4, border_radius=5)

    minus_text4 = font_number.render("-", True, (255, 255, 255))
    plus_text4 = font_number.render("+", True, (255, 255, 255))

    screen.blit(minus_text4, minus_text4.get_rect(center=minus_button4.center))
    screen.blit(plus_text4, plus_text4.get_rect(center=plus_button4.center))

    number_text4 = font_number.render(str(number4), True, (255, 255, 255))
    screen.blit(number_text4, number_text4.get_rect(center=(700, 590)))

    # UPDATE DISPLAY
    pygame.display.update()

    clock.tick(60)

# CLOSE PYGAME
pygame.quit()
