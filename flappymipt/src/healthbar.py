import pygame as pg

from src.settings import HB_BG_COLOR, HB_FG_COLOR
from src.settings import HB_WIDTH, HB_HEIGHT, HB_INIT_POS

class Healthbar:
    def __init__(self, max_val, br = 9):
        self.x, self.y = HB_INIT_POS
        self.width = HB_WIDTH
        self.height = HB_HEIGHT

        self.max = max_val
        self.br = 7

    def draw(self, surface, val):
        ratio = max(0, min(1, val/self.max))
        health = int(self.width * ratio)

        pg.draw.rect(
            surface,
            (255, 255, 255), 
            (self.x, self.y, self.width, self.height), 
            width=2,
            border_radius=self.br
        )

        pg.draw.rect(
            surface, 
            HB_BG_COLOR, 
            (self.x, self.y, self.width, self.height),
            border_radius=self.br
        )
        pg.draw.rect(
            surface, 
            HB_FG_COLOR, 
            (self.x, self.y, health, self.height),
            border_radius=self.br
        )