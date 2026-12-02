##### SCREEN SETTINGS #####
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600

SCREEN_CAPTION = "FlappyMIPT"
SCREEN_BACKGROUND = "flappymipt/src/assets/background.png"

FPS = 60


##### PLAYER SETTINGS #####
INIT_POS = (SCREEN_WIDTH//4, SCREEN_HEIGHT//2)

GRAVITY_BOOST = 0.5
FLAP_SPEED = -9 #initial takeoff speed
INIT_SPEED = 0
MAX_SPEED = 12 #maximum drop velocity

MAX_HP = 100

STIRD_IMAGE = "flappymipt/src/assets/stird.png"
STIRD_SCALE = (60, 60)


##### PROFESSORS SETTINGS #####
PROFS_IMAGES = [
    "flappymipt/src/assets/prof1.png",
    "flappymipt/src/assets/prof2.png",
    "flappymipt/src/assets/prof3.png"
    ]
PROFS_DAMAGES = [5, 10, 15]

PROFS_TYPES = list(zip(PROFS_IMAGES, PROFS_DAMAGES))

PROF_SPEED = 5
PROF_VISOTA = 70
PROF_SHIRINA = 70
PROF_PROB = 50

##### COFFEES SETTINGS #####
COFFEES_IMAGE = "flappymipt/src/assets/coffee.png"

COFFEE_PROB = 50
COFFEE_SPEED = 5
COFFEE_SCALE = (25, 40)

##### BOTTLES SETTINGS #####
BOTTLES_IMAGES = (
    "flappymipt/src/assets/bottle1.png", 
    "flappymipt/src/assets/bottle2.png",
    "flappymipt/src/assets/bottle3.png",
    "flappymipt/src/assets/bottle4.png"
    )

BOTTLES_WIDTH = 50
MAX_BOTTLES_HEIGHT = 420
MIN_BOTTLES_HEIGHT = 150



BOTTLE_PROB = 200
BOTTLE_SPEED = 5


##### MOBS SETTINGS #####
MOBS_MIN_SPAWN_TIME = 800 #0.8 sec
MOBS_MAX_SPAWN_TIME = 1000 #1 sec
MOBS_DELAY_SPAWN_TIME = 500 #0.5 sec

MOBS_X_GAP = 50 #indentation from the edge of the screen where mobs are created
SPEED_FAST_BOOST = 7
SPEED_SLOW_BOOST = -4

FAST_BOOST_TIME = 5000 #3 sec
SLOW_BOOST_TIME = 3000 #2 sec

##### HEALTHBAR SETTINGS #####
HB_BG_COLOR = (200, 40, 40)
HB_FG_COLOR = (40, 200, 40)

HB_WIDTH = 270
HB_HEIGHT = 25
HB_INIT_POS = (SCREEN_WIDTH - (HB_WIDTH*12)//10, (SCREEN_HEIGHT*9)//10)

##### SCORE SETTINGS #####
FONT_SIZE = 48

SCORE_POS = (SCREEN_WIDTH-90, 40)