import pygame as pg
from random import randint, choices, choice

from src.settings import SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_CAPTION, SCREEN_BACKGROUND
from src.settings import FPS
from src.settings import MOBS_MIN_SPAWN_TIME, MOBS_MAX_SPAWN_TIME, MOBS_DELAY_SPAWN_TIME
from src.settings import PROF_PROB, COFFEE_PROB, BOTTLE_PROB
from src.settings import PROFS_TYPES, BOTTLES_IMAGES
from src.settings import MAX_HP

from src.settings import SPEED_FAST_BOOST, SPEED_SLOW_BOOST, FAST_BOOST_TIME, SLOW_BOOST_TIME

from src.timer import Timer
from src.healthbar import Healthbar
from src.counter import Counter

from src.sprites.stird import Stird
from src.sprites.professor import Professor
from src.sprites.coffee import Coffee
from src.sprites.bottles import Bottle


##### MAIN #####
def main():
    pg.init()

    screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pg.display.set_caption(SCREEN_CAPTION)

    bg_raw = pg.image.load(SCREEN_BACKGROUND).convert()
    background = pg.transform.scale(bg_raw, (SCREEN_WIDTH, SCREEN_HEIGHT))

    dark_theme = pg.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    dark_theme.fill((145, 145, 145))

    background.blit(dark_theme, (0, 0), special_flags=pg.BLEND_MULT)

    clock = pg.time.Clock()
    hb = Healthbar(MAX_HP)
    counter = Counter()


    start_ticks = pg.time.get_ticks()

    ##### SPRITES #####
    sprites = pg.sprite.Group()
    professors = pg.sprite.Group() #it's needed to handle collisions with professors!
    coffees = pg.sprite.Group() #it's needed to handle collisions with coffes!
    bottles = pg.sprite.Group()

    mobs = [Bottle, Professor, Coffee]
    groups = [bottles, professors, coffees]
    weights = [BOTTLE_PROB, PROF_PROB, COFFEE_PROB]

    stird = Stird()
    sprites.add(stird)

    mobs_spawn_timer = Timer()
    mobs_spawn_timer.start(randint(MOBS_MAX_SPAWN_TIME - MOBS_DELAY_SPAWN_TIME, MOBS_MAX_SPAWN_TIME))

    speed_boost_timer = Timer()
    speed_boost = 0

    run = True
    while run:
        for e in pg.event.get():
            if e.type == pg.QUIT:
                run = False

            ##### Stird's processing #####
            if e.type == pg.KEYDOWN:
                if e.key in (pg.K_SPACE, pg.K_UP):
                    stird.flap()
            if e.type == pg.MOUSEBUTTONDOWN and e.button == 1:
                stird.flap()

        ##### UPDATING #####
        if mobs_spawn_timer.ready(): #spawning timer
            mob_ind = choices(range(len(mobs)), weights=weights, k=1)[0] #

            if mobs[mob_ind] is Professor:
                mob = mobs[mob_ind](*choice(PROFS_TYPES))
            elif mobs[mob_ind] is Bottle:
                mob = mobs[mob_ind](choice(BOTTLES_IMAGES))
            else:
                mob = mobs[mob_ind]()
            mob.set_speed_boost(speed_boost)

            sprites.add(mob)
            groups[mob_ind].add(mob)
        
            mobs_spawn_timer.start(randint(MOBS_MIN_SPAWN_TIME, MOBS_MAX_SPAWN_TIME))

        if speed_boost_timer.ready():
            speed_boost = 0
            for sprite in sprites:
                if sprite != stird:
                    sprite.set_speed_boost(speed_boost)
        
        sprites.update()
        counter.set_score((pg.time.get_ticks() - start_ticks)//1000)

        for prof in pg.sprite.spritecollide(stird, professors, dokill=False):
            if prof.has_hit == False:
                stird.damage(prof.get_damage())
                prof.has_hit = True
            
            if stird.get_hp() == 0:
                run = False

            for sprite in sprites:
                if sprite != stird:
                    sprite.set_speed_boost(SPEED_SLOW_BOOST)
            speed_boost_timer.start(SLOW_BOOST_TIME)
            speed_boost = SPEED_SLOW_BOOST

        if pg.sprite.spritecollide(stird, coffees, True, pg.sprite.collide_mask):
            stird.heal(15)
            for sprite in sprites:
                if sprite != stird:
                    sprite.set_speed_boost(SPEED_FAST_BOOST)
            speed_boost_timer.start(FAST_BOOST_TIME)
            speed_boost = SPEED_FAST_BOOST

        if pg.sprite.spritecollide(stird, bottles, dokill=False):
            run = False


        ##### DRAWING #####
        screen.blit(background, (0, 0))
        sprites.draw(screen)
        hb.draw(screen, stird.get_hp())
        screen.blit(*counter.get_score())
        pg.display.flip()

        clock.tick(FPS)
        
    pg.quit()


if __name__ == "__main__":
    main()