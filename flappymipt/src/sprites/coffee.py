import pygame as pg
from random import randint


from src.settings import SCREEN_WIDTH, SCREEN_HEIGHT
from src.settings import MOBS_X_GAP, COFFEES_IMAGE


class Coffee(pg.sprite.Sprite):
    def __init__(self):
        super().__init__()

        raw_image = pg.image.load(COFFEES_IMAGE).convert_alpha()
        self.image = pg.transform.scale(raw_image, (25, 40))
        #self.image = pg.Surface((30, 30))
        #self.image.fill((255, 0, 0))
        

        self.rect = self.image.get_rect()
        self.rect.left = SCREEN_WIDTH + MOBS_X_GAP
        self.rect.top = randint(0, SCREEN_HEIGHT - self.rect.height)
        self.speed = 5

    def update(self):
        self.rect.x -= self.speed

        if self.rect.right <= 0: #going off-screen
            self.kill() #cleaning up resourcesg