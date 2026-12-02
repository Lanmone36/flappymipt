import pygame as pg

from src.settings import FONT_SIZE, SCORE_POS

class Counter:
    def __init__(self):
        self.score = 0

        self.font = pg.font.Font(None, FONT_SIZE)

    def get_score(self):
        score_surface = self.font.render(f"Счёт: {self.score}", True, (0, 0, 0))
        score_rect = score_surface.get_rect(center=SCORE_POS)

        return (score_surface, score_rect)

    def set_score(self, val):
        self.score = val