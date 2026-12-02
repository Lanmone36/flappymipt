import pygame as pg

from src.settings import SCREEN_WIDTH, SCREEN_HEIGHT
from src.settings import MOBS_X_GAP

class Bottle(pg.sprite.Sprite):

    def __init__(self, img_path):
        super().__init__()
        
        raw_image = pg.image.load(img_path).convert_alpha()
        self.image = pg.transform.scale(raw_image, (30, 70))

        self.rect = self.image.get_rect()
        self.speed = 5

        self.rect.bottom = SCREEN_HEIGHT
        self.rect.left = SCREEN_WIDTH + MOBS_X_GAP

    def update(self):
        self.rect.x -= self.speed

        if self.rect.right <= 0: #going off-screen
            self.kill() #cleaning up resources
