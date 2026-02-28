from circleshape import CircleShape
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT , PLAYER_RADIUS , LINE_WIDTH, ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS, ASTEROID_MIN_RADIUS, ASTEROID_KINDS, ASTEROID_SPAWN_RATE_SECONDS
from logger import log_state , log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x,y ,radius):
        super().__init__(x,y,radius)
        # initialize velocity to a zero vector to avoid NameError
        self.velocity = pygame.Vector2(0, 0)
    def draw(self, screen):
        # draw at this asteroid's own position and radius
        center = (int(self.position.x), int(self.position.y))
        self.surface = pygame.draw.circle(
            screen, "white", center, int(self.radius), LINE_WIDTH
        )

    def split(self):
        # if the asteroid is already at minimum size, just remove it
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
            return []

        # log the split event
        log_event("asteroid_split")

        # pick a random split angle between 20 and 50 degrees
        random_angle = random.uniform(20, 50)

        # rotate the current velocity to create two new directions
        v1 = self.velocity.rotate(random_angle)
        v2 = self.velocity.rotate(-random_angle)

        # new radius for the smaller asteroids
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # create two new asteroids at the same position
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a2 = Asteroid(self.position.x, self.position.y, new_radius)

        # give them the rotated velocities and scale them up slightly
        a1.velocity = v1 * 1.2
        a2.velocity = v2 * 1.2

        # remove the original asteroid from groups
        self.kill()

        return [a1, a2]

    def update(self, dt):
        # move the asteroid according to its velocity
        self.position += self.velocity * dt

