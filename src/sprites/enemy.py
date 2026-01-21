import pygame
import math
from src.settings import ENEMY_SPEED, ENEMY_VISION_RADIUS, ENEMY_FOV, PLAYER_SIZE, LAYER_ACTORS
from src.collision import collide_with_walls


class Enemy(pygame.sprite.Sprite):
    def __init__(self, pos, route, level):
        super().__init__()
        self._layer = LAYER_ACTORS

        # Спрайт (красный треугольник)
        self.original_image = pygame.Surface(PLAYER_SIZE, pygame.SRCALPHA)
        pygame.draw.polygon(self.original_image, (255, 50, 50),
                            [(PLAYER_SIZE[0] // 2, 0), (0, PLAYER_SIZE[1]), (PLAYER_SIZE[0], PLAYER_SIZE[1])])

        self.image = self.original_image
        self.rect = self.image.get_rect(center=pos)  # ← Обязательно!
        self.pos = pygame.Vector2(pos)
        self.vel = pygame.Vector2(0, 0)

        self.level = level
        self.route = [pygame.Vector2(p) for p in route] if route else []
        self.current_point_idx = 0

        self.state = "patrol"
        self.look_dir = pygame.Vector2(1, 0)

    def can_see_player(self):
        to_player = self.level.player.pos - self.pos
        dist = to_player.length()
        if dist > ENEMY_VISION_RADIUS:
            return False

        if dist > 0:
            angle = self.look_dir.angle_to(to_player)
            if abs(angle) > ENEMY_FOV / 2:
                return False

        # Raycast (упрощённый)
        for wall in self.level.walls:
            if wall.rect.clipline(self.pos, self.level.player.pos):
                return False

        return True

    def patrol(self, dt):
        if not self.route:
            return

        target = self.route[self.current_point_idx]
        direction = target - self.pos
        dist = direction.length()

        if dist < 5:
            self.current_point_idx = (self.current_point_idx + 1) % len(self.route)
        else:
            self.vel = direction.normalize() * (ENEMY_SPEED * 0.5)
            self.look_dir = direction.normalize()

    def chase(self, dt):
        direction = self.level.player.pos - self.pos
        if direction.length() > 0:
            self.vel = direction.normalize() * ENEMY_SPEED
            self.look_dir = direction.normalize()

    def rotate(self):
        angle = self.look_dir.angle_to(pygame.Vector2(0, -1))
        self.image = pygame.transform.rotate(self.original_image, angle)
        self.rect = self.image.get_rect(center=self.rect.center)

    def die(self):
        self.level.spawn_blood(self.pos)
        print("Враг уничтожен!")
        self.kill()

    def update(self, dt):
        # Логика состояний
        if self.can_see_player():
            self.state = "chase"

        if self.state == "patrol":
            self.patrol(dt)
        elif self.state == "chase":
            self.chase(dt)

        # Физика + КОЛЛИЗИИ (важно!)
        self.pos.x += self.vel.x * dt
        self.rect.centerx = self.pos.x
        collide_with_walls(self, self.level.walls, 'x')

        self.pos.y += self.vel.y * dt
        self.rect.centery = self.pos.y
        collide_with_walls(self, self.level.walls, 'y')
        self.rect.center = self.pos  # ← ВАЖНО: синхронизация rect после коллизий

        self.rotate()

        # Убийство от пуль
        if pygame.sprite.spritecollide(self, self.level.bullets, True):
            self.die()
