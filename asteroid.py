import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            #create a random angle for the new asteroids to split
            angle = random.uniform(20, 50)
            #create a new radius that is one tick smaller than the old asteroid
            new_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
            #create two asteroids of the new radius at the center of the old asteroid
            first_asteroid = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
            second_asteroid = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
            #set the new asteroids velocities to the old asteroid * 1.2 heading in the new angle direction
            first_asteroid.velocity = self.velocity.rotate(angle) * 1.2
            second_asteroid.velocity = self.velocity.rotate(-angle) * 1.2
