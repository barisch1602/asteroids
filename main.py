# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
from constants import *
from player import *
from asteroidfield import *
from shot import *


def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.shots = shots
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids,updatable,drawable)
    Shot.containers = (shots, updatable,drawable)
    AsteroidField.containers = updatable
    field = AsteroidField()
    ship_game = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2,PLAYER_RADIUS)
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        for ast in asteroids:
            for bul in shots:
                if bul.collision(ast):
                    ast.split()
                    bul.kill()
        for ast in asteroids:
            if ast.collision(ship_game):
                print("Game over!")
                return
        screen.fill(color="black")
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()
        dt = (clock.tick(60))/1000
if __name__ == "__main__":
    main()
