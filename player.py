from constants import PLAYER_RADIUS
from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH , PLAYER_SPEED, PLAYER_TURN_SPEED , SHOT_SPEED , PLAYER_SHOT_COOLDOWN_SECONDS
from shot import Shot
class Player(CircleShape):
    def __init__(self,x,y):
        super().__init__(x,y,PLAYER_RADIUS)
        self.rotation = 0
        # cooldown timer for firing shots; when >0 the player cannot shoot
        # until it counts back down to zero. initialized ready to fire.
        self.shot_cooldown = 0
    
    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    def draw(self, screen):
        # must override
        pygame.draw.polygon(screen,"white", self.triangle(), LINE_WIDTH)
    def rotate(self,dt):
        self.rotation += PLAYER_TURN_SPEED * dt
    
    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def update(self, dt):
        # decrement cooldown timer, never going below zero
        if self.shot_cooldown > 0:
            self.shot_cooldown -= dt
            if self.shot_cooldown < 0:
                self.shot_cooldown = 0

        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)

        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            # only fire if the cooldown has expired
            if self.shot_cooldown <= 0:
                self.shoot()
    def shoot(self):
        # create a shot at the player's current position
        shot = Shot(self.position.x, self.position.y, 5)
        # the player's "forward" vector uses (0, 1) rotated by the current
        # rotation; use the same basis so shots go in the direction the ship
        # is facing instead of backwards
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        shot.velocity = forward * SHOT_SPEED

        # reset cooldown timer so the player must wait before firing again
        self.shot_cooldown = PLAYER_SHOT_COOLDOWN_SECONDS

