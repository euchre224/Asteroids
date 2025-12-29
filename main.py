import pygame
from player import *
from constants import *
from logger import log_state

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
    player_ob = Player(x, y)

    while screen:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        player_ob.update(dt)
        poslist = player_ob.triangle()
        player_ob.draw(screen, "white", poslist, LINE_WIDTH)
        pygame.display.flip()
        dt = clock.tick(60)/1000
        ##print(dt)


if __name__ == "__main__":
    main()
