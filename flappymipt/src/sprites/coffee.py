import pygame as pg


from src.settings import SCREEN_WIDTH, SCREEN_HEIGHT

class Coffee(pg.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pg.Surface((50, 50))
        self.image.fill((139, 69, 19))

        self.rect = self.image.get_rect()
        self.rect.center = (SCREEN_WIDTH//2, SCREEN_HEIGHT//2)

    def update(self):
        

        if self.rect.right <= 0: #going off-screen
            self.kill() #cleaning up resources