import sys
import pygame
import constants
import circleshape
from player import Player
from logger import log_state
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
from shot import Shot


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")
    
    #initialize the game and create game constants
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0  
    
    #create new sprite groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    #create new containers to associate above sprite groups to each class
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Player.containers = (updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
        
    #create the playing field
    new_asteroidfield = AsteroidField()
    
    #create the player
    player = Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)

    #Game loop
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT: #check if the game window has been closed
                return
        dt = clock.tick(60) / 1000   #set the fps (60)
        screen.fill("black") #make the window a black screen
        updatable.update(dt) #update all objects with the updatable group (all sprites) 
        for a in asteroids:
            for s in shots:
                if s.collides_with(a): #check if an shot collides with an asteroid
                    log_event("asteroid_shot")
                    a.split() #split the asteroid (kills if small)
                    s.kill() #remove the shot
        for a in asteroids: #check if an asteroid collides with a player
            if a.collides_with(player):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
        for drawables in drawable:
            drawables.draw(screen) #redraw all drawable sprites
        pygame.display.flip()   

if __name__ == "__main__":
    main()
