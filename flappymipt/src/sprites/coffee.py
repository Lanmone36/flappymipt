import pygame as pg
from random import randint

from src.settings import SCREEN_WIDTH, SCREEN_HEIGHT
from src.settings import MOBS_X_GAP


class Coffee(pg.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pg.Surface((50, 50))
        self.image.fill((139, 69, 19))

        self.rect = self.image.get_rect()
        self.rect.left = SCREEN_WIDTH + MOBS_X_GAP
        self.rect.top = randint(0, SCREEN_HEIGHT - self.rect.height)
        self.speed = 5

    def update(self):
        self.rect.x -= self.speed

        if self.rect.right <= 0: #going off-screen
            self.kill() #cleaning up resourcesg