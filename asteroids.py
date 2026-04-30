import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
from logger import log_event
import random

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
        log_event("asteroid_split")
        
        new_asteroid_velocity_1 = self.velocity.rotate(random.uniform(20, 50))
        new_asteroid_velocity_2 = self.velocity.rotate(random.uniform(20, 50))

        new_asteroid_radius_1 = self.radius - ASTEROID_MIN_RADIUS
        new_asteroid_radius_2 = self.radius - ASTEROID_MIN_RADIUS

        new_asteroid_1 = Asteroid(self.position.x, self.position.y, new_asteroid_radius_1)
        new_asteroid_2 = Asteroid(self.position.x, self.position.y, new_asteroid_radius_2)

        new_asteroid_1.velocity = new_asteroid_velocity_1 * 1.2
        new_asteroid_2.velocity = new_asteroid_velocity_2 * 1.2

