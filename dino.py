#!/usr/bin/env python3
import os, sys, platform, random, time
import os, sys, platform
import platform
try:
    import curses
except ImportError:
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "windows-curses"])
    import curses, os, random, time

HS_FILE = (
    os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "dino_highscore")
    if platform.system() == "Windows" else
    os.path.expanduser("~/Library/Application Support/dino_highscore")
    if platform.system() == "Darwin" else
    os.path.expanduser("~/.local/share/dino_highscore")
)

DINO_RUN_1 = [
    "       ▄███████▄",
    "       ██▄██████",
    "       █████████",
    "       █████▀▀▀▀",
    "█    ▄███████▀█ ",
    "██▄▄█████████   ",
    " ▀█████████▀    ",
    "   ▀██████▀     ",
    "    ██  ▀█      ",
    "    ▀█▄         ",
]
DINO_RUN_2 = [
    "       ▄███████▄",
    "       ██▄██████",
    "       █████████",
    "       █████▀▀▀▀",
    "█    ▄███████▀█ ",
    "██▄▄█████████   ",
    " ▀█████████▀    ",
    "   ▀██████▀     ",
    "    ▀█  ██      ",
    "        ▀█▄     ",
]
DINO_DEAD = [
    "       ▄███████▄",
    "       ██▀▄█████",
    "       █████████",
    "       █████▀▀▀▀",
    "█    ▄███████▀█ ",
    "██▄▄█████████   ",
    " ▀█████████▀    ",
    "   ▀██████▀     ",
    "    ██  ██      ",
    "    ▀█▄ ▀█▄     ",
]
DINO_DUCK_1 = [
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "█    ▄▄████████▄",
    "██▄▄████████▀███",
    " ▀██████████▀▀█▀",
    "   ██    ▀█     ",
    "   ▀█▄          ",
]
DINO_DUCK_2 = [
    "                ",
    "                ",
    "                ",
    "                ",
    "                ",
    "█    ▄▄████████▄",
    "██▄▄████████▀███",
    " ▀██████████▀▀█▀",
    "   ▀█    ██     ",
    "         ▀█▄    ",
]

CACTI = [
    [
        "    ▄▄    ",
        "    ██    ",
        "▄█  ██  █▄",
        "██  ██  ██",
        "██████████",
        " ▀██████▀ ",
        "    ██    ",
        "    ██    ",
        "    ██    ",
    ],
    [
        "   ▄▄     ",
        "   ██   ▄▄",
        "▄█ ██   ██",
        "██ ██ ▄███",
        "████████▀ ",
        " ▀████▀   ",
        "   ██     ",
        "   ██     ",
    ],
    [
        "   ▄▄      ▄▄   ",
        "   ██      ██   ",
        "▄█ ██ █▄ ▄███ █▄",
        "████████ ███████",
        " ▀████▀   ▀███▀ ",
        "   ██      ██   ",
        "   ██      ██   ",
        "   ██      ██   ",
    ],
    [
        "   ▄▄      ▄▄      ▄▄   ",
        "   ██      ██      ██   ",
        "▄█ ██ █▄ ▄███ █▄ ▄███ █▄",
        "████████ ███████ ███████",
        " ▀████▀   ▀███▀   ▀███▀ ",
        "   ██      ██      ██   ",
        "   ██      ██      ██   ",
        "   ██      ██      ██   ",
    ],
]

BIRD_1 = [
    "     ▄██▄    ",
    "  ▄▄██████▄  ",
    "▄███████████▀",
    "   ▀▀▀  ▀▀▀  ",
]
BIRD_2 = [
    "             ",
    "   ▄██████▄  ",
    "▄███████████▀",
    "  ▀▀█▄  ▄█▀▀ ",
]

CLOUD = [
    "   ▄▄████▄▄   ",
    " ▄██████████▄ ",
]

def spawn_cloud(clouds, start_x, max_x, ground):
    y_min = max(3, ground - 15)
    y_max = max(4, ground - 11)
    for _ in range(30):
        x = float(random.randint(int(start_x), max(int(start_x) + 10, int(max_x))))
        y = random.randint(y_min, y_max)
        if all(abs(x - c[0]) >= 24 or abs(y - c[1]) >= 3 for c in clouds):
            return [x, y]
    return [float(max_x + 25), random.randint(y_min, y_max)]

def load_hs():
    try:
        return int(open(HS_FILE).read().strip())
    except Exception:
        return 0

def save_hs(val):
    os.makedirs(os.path.dirname(HS_FILE), exist_ok=True)
    open(HS_FILE, "w").write(str(val))

def main(stdscr):
    curses.curs_set(0)
    curses.set_escdelay(25)
    stdscr.nodelay(True)
    curses.start_color()
    curses.use_default_colors()
    curses.init_pair(1, curses.COLOR_CYAN, -1)
    curses.init_pair(2, curses.COLOR_BLUE, -1)
    curses.init_pair(3, curses.COLOR_WHITE, -1)

    hs = load_hs()
    h, w = stdscr.getmaxyx()
    ground = h // 2 + 3
    dino_x = 12
    dino_y = float(ground)
    vel_y = 0.0
    duck_timer = 0
    obstacles = []
    clouds = []
    for _ in range(12):
        clouds.append(spawn_cloud(clouds, 6, max(40, w - 16), ground))
    pebbles = [[random.randint(1, max(10, w - 2)), random.choice(["·", "▪", "▫", "─"])] for _ in range(18)]
    score = 0
    speed = 1.15
    tick = 0
    next_spawn = 55
    flash_timer = 0
    flash_val = 0

    elapsed = 0.0
    last_t = time.monotonic()
    while True:
        h, w = stdscr.getmaxyx()
        ground = h // 2 + 3

        key = stdscr.getch()
        if key in (ord("q"), ord("Q")):
            break
        if key in (ord("p"), ord("P"), 27):
            pause_msg = "PAUSED  |  Press [ESC] to Resume   [Q] Quit"
            stdscr.addstr(max(3, ground - 8), max(2, (w - len(pause_msg)) // 2), pause_msg[:w - 3], curses.color_pair(3) | curses.A_BOLD)
            stdscr.refresh()
            stdscr.nodelay(False)
            while True:
                c = stdscr.getch()
                if c in (ord("p"), ord("P"), 27, ord(" ")):
                    stdscr.nodelay(True)
                    last_t = time.monotonic()
                    break
                if c in (ord("q"), ord("Q")):
                    return
        if key in (ord(" "), curses.KEY_UP, ord("w"), ord("W")) and dino_y >= ground:
            vel_y = -3.05
            duck_timer = 0
        if key in (curses.KEY_DOWN, ord("s"), ord("S")):
            if dino_y < ground:
                vel_y = max(vel_y, 1.5)
            else:
                duck_timer = 10

        if duck_timer > 0:
            duck_timer -= 1

        dino_y += vel_y
        if dino_y < ground:
            vel_y += 0.24
        else:
            dino_y = float(ground)
            vel_y = 0.0

        tick += 1
        next_spawn -= 1
        if next_spawn <= 0:
            if score >= 2000 and random.random() < 0.65:
                bird_offset = random.choice([5, 20])
                obstacles.append({
                    "x": float(w - 14),
                    "offset": bird_offset,
                    "type": "bird",
                    "w": 13,
                    "h": 4,
                })
            else:
                shape = random.choice(CACTI[2:] if score >= 2000 else CACTI[:3])
                obstacles.append({
                    "x": float(w - 14),
                    "offset": 0,
                    "type": "cactus",
                    "shape": shape,
                    "w": len(shape[0]),
                    "h": len(shape),
                })
            if score >= 2000:
                next_spawn = random.randint(max(28, int(44 / speed)), max(46, int(72 / speed)))
            else:
                next_spawn = random.randint(max(42, int(68 / speed)), max(68, int(105 / speed)))

        for ob in obstacles:
            ob["x"] -= speed
        obstacles = [ob for ob in obstacles if ob["x"] > -16]

        for cl in clouds:
            cl[0] -= speed * 0.25
            if cl[0] < -20:
                others = [c for c in clouds if c is not cl]
                nxt = spawn_cloud(others, w + 4, w + 45, ground)
                cl[0], cl[1] = nxt[0], nxt[1]

        for pb in pebbles:
            pb[0] -= speed
            if pb[0] < 1:
                pb[0] = float(w - 2)
                pb[1] = random.choice(["·", "▪", "▫", "─"])

        dy = int(round(dino_y))
        is_ducking = duck_timer > 0 and dy >= ground
        dino_top = dy - (2 if is_ducking else 5)
        dino_bot = dy
        dino_left = dino_x + 6
        dino_right = dino_x + (18 if is_ducking else 17)

        hit = False
        for ob in obstacles:
            ox1 = int(round(ob["x"])) + 2
            ox2 = ox1 + ob["w"] - 4
            oy2 = ground - ob["offset"]
            oy1 = oy2 - ob["h"] + 1
            if dino_right >= ox1 and dino_left <= ox2 and dino_bot >= oy1 and dino_top <= oy2:
                hit = True
                break

        stdscr.erase()
        night = (score // 1000) % 2 == 1
        sky_attr = curses.color_pair(2) | curses.A_DIM if night else curses.color_pair(1) | curses.A_DIM

        for cl in clouds:
            cx = int(round(cl[0]))
            for i, line in enumerate(CLOUD):
                if 2 <= cl[1] + i < ground - 10:
                    for ci, ch in enumerate(line):
                        if ch != " " and 0 <= cx + ci < w - 1:
                            stdscr.addstr(cl[1] + i, cx + ci, ch, sky_attr)

        if 0 <= ground + 1 < h:
            stdscr.addstr(ground + 1, 0, "▀" * (w - 1), curses.color_pair(2))
        if 0 <= ground + 2 < h:
            for pb in pebbles:
                px = int(round(pb[0]))
                if 0 <= px < w - 1:
                    stdscr.addstr(ground + 2, px, pb[1], curses.color_pair(1) | curses.A_DIM)

        for ob in obstacles:
            ox = int(round(ob["x"]))
            oy = ground - ob["offset"]
            lines = (BIRD_1 if (tick // 5) % 2 == 0 else BIRD_2) if ob["type"] == "bird" else ob["shape"]
            for i, line in enumerate(lines):
                row = oy - len(lines) + 1 + i
                if 0 <= row < h - 1 and -len(line) < ox < w - 1:
                    s_part = line[-ox:] if ox < 0 else line; draw_x = 0 if ox < 0 else ox; (s_part and draw_x < w - 1) and stdscr.addstr(row, draw_x, s_part[:w - 1 - draw_x], curses.color_pair(1))

        frame = (tick // 4) % 2 == 0
        if hit:
            sprite = DINO_DEAD
        elif is_ducking:
            sprite = DINO_DUCK_1 if frame else DINO_DUCK_2
        else:
            sprite = DINO_RUN_1 if frame else DINO_RUN_2

        for i, line in enumerate(sprite):
            row = dy - len(sprite) + 1 + i
            if 0 <= row < h - 1:
                for col_i, ch in enumerate(line):
                    if ch != " ":
                        stdscr.addstr(row, dino_x + col_i, ch, curses.color_pair(3) | curses.A_BOLD)

        if score > 0 and score % 100 == 0:
            flash_timer = 18
            flash_val = score

        if flash_timer > 0:
            flash_timer -= 1
            disp_score = f"*{flash_val:05d}*" if (flash_timer // 3) % 2 == 0 else "       "
        else:
            disp_score = f"{score:05d}"

        mode_tag = "NIGHT" if night else "DAY"
        now_t = time.monotonic()
        if not hit:
            elapsed += now_t - last_t
        last_t = now_t
        mins, secs = divmod(int(elapsed), 60)
        time_str = f"{mins:02d}:{secs:02d}"
        header = f"[ DINO RUN | {mode_tag} ]   TIME: {time_str}   SCORE: {disp_score}   BEST: {max(hs, score):05d}   [SPACE/UP: Jump | DOWN: Duck | ESC/P: Pause | Q: Quit]"
        stdscr.addstr(1, 2, header[:w - 3], curses.color_pair(1) | curses.A_BOLD)

        if hit:
            if score > hs:
                save_hs(score)
                hs = score
            msg = f"GAME OVER  |  TIME: {time_str}  |  SCORE: {score}  |  BEST: {hs}  |  [R] Retry   [Q] Quit"
            stdscr.addstr(max(3, ground - 8), max(2, (w - len(msg)) // 2), msg[:w - 3], curses.color_pair(3) | curses.A_BOLD)
            stdscr.refresh()
            stdscr.nodelay(False)
            while True:
                c = stdscr.getch()
                if c in (ord("r"), ord("R")):
                    return main(stdscr)
                if c in (ord("q"), ord("Q")):
                    return

        score += 1
        speed = min(3.4, 1.15 + score / 850.0 + (0.45 if score >= 2000 else 0.0))
        stdscr.refresh()
        time.sleep(0.03)

curses.wrapper(main)
