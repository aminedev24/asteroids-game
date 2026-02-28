import pygame
from constants import  SCREEN_HEIGHT , SCREEN_WIDTH
from logger import log_state , log_event
from player import Player
from asteroid import Asteroid
from astroidField import AsteroidField
import sys
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}, Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids")
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    astroidField = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable)
    Asteroid.containers = (asteroids,updatable, drawable) 
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2,  SCREEN_HEIGHT /2)
    astroidField = AsteroidField()
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        screen.fill(("black"))
        #player.draw(screen)
        #player.update(dt)
        for drawable_item in drawable:
            drawable_item.draw(screen)
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collide_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if asteroid.collide_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    print("Asteroid split or destroyed!")
                    shot.kill()
        

        pygame.display.flip()
        dt = clock.tick(60) / 1000.0  # Limit to 60 FPS and convert to seconds
       #dt clock.get_time() / 1000.0  # Delta time in seconds

        #print(f"Delta time: {dt}")
if __name__ == "__main__":
    main()
