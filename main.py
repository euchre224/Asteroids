import pygame
import sys
from player import *
from circleshape import *
from shot import *
from constants import *
from logger import log_state, log_event
from asteroidfield import *
from asteroid import *

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    #print("Hello from asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0

    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable)

    player_ob = Player(x, y)
    AF_ob = AsteroidField()


    while screen:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        #player_ob.update(dt)
        #poslist = player_ob.triangle()
        #player_ob.draw(screen, "white", poslist, LINE_WIDTH)
        updatable.update(dt)
        for asteroid in asteroids:
            collision_check = player_ob.collides_with(asteroid)
            if collision_check == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                collision_check = shot.collides_with(asteroid)
                if collision_check == True:
                    log_event("asteroid_shot")
                    pygame.sprite.Sprite.kill(shot)
                    pygame.sprite.Sprite.kill(asteroid)
        
        poslist = player_ob.triangle()
        for item in drawable:
            item.draw(screen, "white", poslist, LINE_WIDTH)
        pygame.display.flip()
        dt = clock.tick(60)/1000
        ##print(dt)


if __name__ == "__main__":
    main()
