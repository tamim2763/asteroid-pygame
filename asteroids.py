from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self,dt):
        self.position += (self.velocity * dt)

    def split(self):
        if self.radius==ASTEROID_MIN_RADIUS:
            return self.kill()
        else:
            log_event("asteroid_split")
            angle=random.uniform(20,50)
            new_velocity1=self.velocity.rotate(angle)
            new_velocity2=self.velocity.rotate(-angle)
            new_radius=self.radius - ASTEROID_MIN_RADIUS
            ast1=Asteroid(self.position.x,self.position.y,new_radius)
            ast2=Asteroid(self.position.x,self.position.y,new_radius)
            ast1.velocity=new_velocity1*1.2
            ast2.velocity=new_velocity2*1.2
            return self.kill()