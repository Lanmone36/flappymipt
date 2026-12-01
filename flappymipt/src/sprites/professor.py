import pygame as pg
from random import randint
from src.settings import SCREEN_WIDTH, SCREEN_HEIGHT, PROF_SPEED, MOBS_X_GAP, PROF_VISOTA, PROF_SHIRINA
from src.settings import SPEED_FAST_BOOST, SPEED_SLOW_BOOST

class Professor(pg.sprite.Sprite):
    def __init__(self, img_path, damage):
        super().__init__()
        
        raw_image = pg.image.load(img_path).convert_alpha()
        self.image = pg.transform.scale(raw_image, (PROF_VISOTA, PROF_SHIRINA))
        #self.image = pg.Surface((30, 30))
        #self.image.fill((255, 0, 0))

        self.rect = self.image.get_rect()
        self.rect.bottomleft = (SCREEN_WIDTH+MOBS_X_GAP,randint(self.rect.height,SCREEN_HEIGHT))

        self.speed = PROF_SPEED
        self.damage = damage
        self.has_hit = False
        self.speed_boost

    def update(self):
        self.rect.x -= self.speed

        if self.rect.right <= 0: #going off-screen
            self.kill() #cleaning up resources

    def set_speed_boost(self, val):
        if val == 1:
            self.speed_boost = 

    def get_damage(self):
        return self.damage
