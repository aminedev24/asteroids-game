from circleshape import CircleShape 
import pygame
from constants import SHOT_SPEED
class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.velocity = pygame.Vector2(0, 0)

    def draw(self, screen):
        center = (int(self.position.x), int(self.position.y))
        self.surface = pygame.draw.circle(
            screen, "red", center, int(self.radius), 0
        )

    def update(self, dt):
        self.position += self.velocity * dt