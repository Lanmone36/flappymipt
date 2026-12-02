import pygame as pg
from random import randint

from src.settings import SCREEN_WIDTH, SCREEN_HEIGHT
from src.settings import MOBS_X_GAP
from src.settings import BOTTLE_SPEED
from src.settings import MIN_BOTTLES_HEIGHT, MAX_BOTTLES_HEIGHT

class Bottle(pg.sprite.Sprite):

    def __init__(self, img_path):
        super().__init__()
        
        raw_image = pg.image.load(img_path).convert_alpha()
        self.image = pg.transform.scale(raw_image, (80, randint(MIN_BOTTLES_HEIGHT, MAX_BOTTLES_HEIGHT)))
        self.rect = self.image.get_rect()

        self.mask = pg.mask.from_surface(self.image)
    
        self.speed = 5

        self.rect.bottom = SCREEN_HEIGHT
        self.rect.left = SCREEN_WIDTH + MOBS_X_GAP

        if randint(0, 1) == 1:
            self.image = pg.transform.rotate(self.image, 180)
            self.rect.top = 0

        self.speed_boost = 0

    def update(self):
        self.rect.x -= self.speed

        if self.rect.right <= 0: #going off-screen
            self.kill() #cleaning up resources

    def speed_update(self):
        self.speed = BOTTLE_SPEED + self.speed_boost
    
    def set_speed_boost(self, boost):
        self.speed_boost = boost
        self.speed_update()