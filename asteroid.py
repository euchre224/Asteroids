from circleshape import *
from constants import *
from logger import *
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        #pass
    
    def draw(self, screen, color, points, LINE_WIDTH):
        pygame.draw.circle(screen, color, self.position, self.radius, LINE_WIDTH)
        

    def update(self, dt):
        self.position += (self.velocity * dt)


    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            new_angle = random.uniform(20, 50)
            new_vel_1 = self.velocity.rotate(new_angle)
            new_vel_2 = self.velocity.rotate(-new_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            as_ob1 = Asteroid(self.position[0], self.position[1], new_radius)
            as_ob2 = Asteroid(self.position[0], self.position[1], new_radius)
            as_ob1.velocity = new_vel_1 * 1.2
            as_ob2.velocity = new_vel_2 * 1.2