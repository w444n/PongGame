from tkinter import *
import random

# =========================
# KONFIGURASI GAME
# =========================

WIDTH = 900
HEIGHT = 500

PAD_W = 10
PAD_H = 100

BALL_RADIUS = 20

INITIAL_SPEED = 8
BALL_X_SPEED = INITIAL_SPEED
BALL_Y_SPEED = INITIAL_SPEED

BALL_SPEED_UP = 1.05
BALL_MAX_SPEED = 20

PLAYER_1_SCORE = 0
PLAYER_2_SCORE = 0

PAD_SPEED = 15
LEFT_PAD_SPEED = 0
RIGHT_PAD_SPEED = 0

# =========================
# MEMBUAT WINDOW
# =========================

root = Tk()
root.title("Pong Game")

canvas = Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="darkgreen"
)

canvas.pack()

# Garis lapangan
canvas.create_line(
    WIDTH / 2,
    0,
    WIDTH / 2,
    HEIGHT,
    fill="white",
    dash=(5, 5)
)

# =========================
# MEMBUAT BOLA
# =========================

ball = canvas.create_oval(
    WIDTH/2 - BALL_RADIUS,
    HEIGHT/2 - BALL_RADIUS,
    WIDTH/2 + BALL_RADIUS,
    HEIGHT/2 + BALL_RADIUS,
    fill="white"
)

# =========================
# MEMBUAT PADDLE
# =========================

left_pad = canvas.create_rectangle(
    20,
    HEIGHT/2 - PAD_H/2,
    20 + PAD_W,
    HEIGHT/2 + PAD_H/2,
    fill="yellow"
)

right_pad = canvas.create_rectangle(
    WIDTH - 30,
    HEIGHT/2 - PAD_H/2,
    WIDTH - 20,
    HEIGHT/2 + PAD_H/2,
    fill="yellow"
)

# =========================
# SCORE
# =========================

score_left = canvas.create_text(
    WIDTH/4,
    40,
    text="0",
    fill="white",
    font=("Arial", 24)
)

score_right = canvas.create_text(
    WIDTH*3/4,
    40,
    text="0",
    fill="white",
    font=("Arial", 24)
)

# =========================
# UPDATE SCORE
# =========================

def update_score(player):
    global PLAYER_1_SCORE
    global PLAYER_2_SCORE

    if player == "left":
        PLAYER_1_SCORE += 1
        canvas.itemconfig(
            score_left,
            text=str(PLAYER_1_SCORE)
        )

    else:
        PLAYER_2_SCORE += 1
        canvas.itemconfig(
            score_right,
            text=str(PLAYER_2_SCORE)
        )

# =========================
# RESET BOLA
# =========================

def reset_ball():
    global BALL_X_SPEED
    global BALL_Y_SPEED

    canvas.coords(
        ball,
        WIDTH/2 - BALL_RADIUS,
        HEIGHT/2 - BALL_RADIUS,
        WIDTH/2 + BALL_RADIUS,
        HEIGHT/2 + BALL_RADIUS
    )

    BALL_X_SPEED = random.choice([-8, 8])
    BALL_Y_SPEED = random.choice([-8, 8])

# =========================
# PANTULAN
# =========================

def bounce():
    global BALL_X_SPEED

    if abs(BALL_X_SPEED) < BALL_MAX_SPEED:
        BALL_X_SPEED *= -BALL_SPEED_UP
    else:
        BALL_X_SPEED *= -1

# =========================
# GERAK BOLA
# =========================

def move_ball():
    global BALL_X_SPEED
    global BALL_Y_SPEED

    x1, y1, x2, y2 = canvas.coords(ball)

    canvas.move(
        ball,
        BALL_X_SPEED,
        BALL_Y_SPEED
    )

    # Atas bawah
    if y1 <= 0 or y2 >= HEIGHT:
        BALL_Y_SPEED *= -1

    # Paddle kiri
    lp = canvas.coords(left_pad)

    if (
        x1 <= lp[2]
        and lp[1] < (y1+y2)/2 < lp[3]
    ):
        bounce()

    # Paddle kanan
    rp = canvas.coords(right_pad)

    if (
        x2 >= rp[0]
        and rp[1] < (y1+y2)/2 < rp[3]
    ):
        bounce()

    # Gol kiri
    if x1 <= 0:
        update_score("right")
        reset_ball()

    # Gol kanan
    if x2 >= WIDTH:
        update_score("left")
        reset_ball()

# =========================
# GERAK PADDLE
# =========================

def move_paddles():

    canvas.move(
        left_pad,
        0,
        LEFT_PAD_SPEED
    )

    canvas.move(
        right_pad,
        0,
        RIGHT_PAD_SPEED
    )

    # Batas kiri
    lx1, ly1, lx2, ly2 = canvas.coords(left_pad)

    if ly1 < 0:
        canvas.move(left_pad, 0, -ly1)

    if ly2 > HEIGHT:
        canvas.move(
            left_pad,
            0,
            HEIGHT - ly2
        )

    # Batas kanan
    rx1, ry1, rx2, ry2 = canvas.coords(right_pad)

    if ry1 < 0:
        canvas.move(right_pad, 0, -ry1)

    if ry2 > HEIGHT:
        canvas.move(
            right_pad,
            0,
            HEIGHT - ry2
        )

# =========================
# KEY PRESS
# =========================

def key_press(event):
    global LEFT_PAD_SPEED
    global RIGHT_PAD_SPEED

    if event.keysym == "w":
        LEFT_PAD_SPEED = -PAD_SPEED

    elif event.keysym == "s":
        LEFT_PAD_SPEED = PAD_SPEED

    elif event.keysym == "Up":
        RIGHT_PAD_SPEED = -PAD_SPEED

    elif event.keysym == "Down":
        RIGHT_PAD_SPEED = PAD_SPEED

# =========================
# KEY RELEASE
# =========================

def key_release(event):
    global LEFT_PAD_SPEED
    global RIGHT_PAD_SPEED

    if event.keysym in ("w", "s"):
        LEFT_PAD_SPEED = 0

    if event.keysym in ("Up", "Down"):
        RIGHT_PAD_SPEED = 0

# =========================
# GAME LOOP
# =========================

def game_loop():
    move_ball()
    move_paddles()

    root.after(
        20,
        game_loop
    )

# =========================
# EVENT
# =========================

canvas.focus_set()

canvas.bind(
    "<KeyPress>",
    key_press
)

canvas.bind(
    "<KeyRelease>",
    key_release
)

game_loop()

root.mainloop()