import sys
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from asteroid import Asteroid
from asteroidfield import AsteroidField
from player import Player
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0

    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Player.containers = (updatable, drawable)
    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroidField = AsteroidField()

    print("updatable count:", len(updatable))
    print("drawable count:", len(drawable))

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)

        asteroids_to_split = []
        shots_to_kill = []

        for a in asteroids:
            collides_player = a.collides_with(player)
            if collides_player == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            
            for s in shots:
                collides_shot = a.collides_with(s)
                if (collides_shot):
                    log_event("asteroid_shot")
                    asteroids_to_split.append(a)
                    shots_to_kill.append(s)

        for a in asteroids_to_split:
            a.split()

        for s in shots_to_kill:
            s.kill()

        for e in drawable:
            e.draw(screen)
        
        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
