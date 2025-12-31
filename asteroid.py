from circleshape import *
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        #pass
    
    def draw(self, screen, color, points, LINE_WIDTH):
        pygame.draw.circle(screen, color, self.position, self.radius, LINE_WIDTH)
        

    def update(self, dt):
        self.position += (self.velocity * dt)