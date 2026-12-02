import pygame as pg
from src.settings import SCREEN_HEIGHT
from src.settings import INIT_POS, GRAVITY_BOOST, FLAP_SPEED, MAX_SPEED, INIT_SPEED
from src.settings import MAX_HP, STIRD_IMAGE, STIRD_SCALE


class Stird(pg.sprite.Sprite):

    def __init__(self):
        super().__init__()

        raw_image = pg.image.load(STIRD_IMAGE).convert_alpha()
        self.image = pg.transform.scale(raw_image, STIRD_SCALE)

        self.rect = self.image.get_rect()
        self.rect.center = INIT_POS

        self.hp = MAX_HP
        self.speed = INIT_SPEED

        self.flappy = False

    def get_hp(self):
        return self.hp
    
    def damage(self, val):
        self.hp = max(0, self.hp-val)
    def heal(self, val):
        self.hp = min(MAX_HP, self.hp+val)

    def flap(self):
        self.speed = FLAP_SPEED

    def update(self):
        self.rect.y += self.speed
        if self.rect.top < 0:
            self.rect.top = 0
            self.speed = 0
        if self.rect.bottom >= SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT
            self.speed = 0

        self.speed = min(self.speed + GRAVITY_BOOST, MAX_SPEED)
