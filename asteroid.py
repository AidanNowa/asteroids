import pygame
import random
from circleshape import *
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(surface=screen, color="white", center=self.position, radius=self.radius, width=2)

    def update(self, dt):
        self.position += (self.velocity * dt)
    
    def split(self):
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        angle = random.uniform(20, 50)
        smaller_radius = self.radius - ASTEROID_MIN_RADIUS
        child_asteroid1 = Asteroid(self.position[0], self.position[1], smaller_radius)
        child_asteroid2 = Asteroid(self.position[0], self.position[1], smaller_radius)

        child_asteroid1.velocity = self.velocity.rotate(angle) * 1.2
        child_asteroid2.velocity = self.velocity.rotate(-angle) * 1.2
        