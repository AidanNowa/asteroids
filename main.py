import pygame
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from shot import *

def main():
    pygame.init()
    print("Starting Asteroids!")
    #print(f"Screen width: {SCREEN_WIDTH}")
    #print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    #FPS management vars
    clock = pygame.time.Clock()
    dt = 0

    updateable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    

    Asteroid.containers = (asteroids, updateable, drawable)
    AsteroidField.containers = (updateable)
    Player.containers = (updateable, drawable)
    Shot.containers = (shots, updateable, drawable)

    player = Player((SCREEN_WIDTH/2), (SCREEN_HEIGHT/2))
    #print(Player.x)
    asteroidField = AsteroidField()
    #game loop
    while(1):
        screen.fill("black")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updateable.update(dt)
        for obj in drawable:
            obj.draw(screen)
        

        for obj in asteroids:
            if(obj.collision_check(player)):
                print("Game over!")
                raise SystemExit()
            for shot in shots:
                if(obj.collision_check(shot)):
                    obj.split()
                    shot.kill()

        time_passed = clock.tick(60) #pause game loop for 1/60th of a second
        dt = time_passed / 1000

        pygame.display.flip() # call last

if __name__ == "__main__":
    main()
