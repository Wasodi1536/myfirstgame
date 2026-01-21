import pygame
from src.settings import BULLET_COLOR


class Bullet(pygame.sprite.Sprite):
    def __init__(self, pos, direction, speed, level):
        super().__init__()
        self._layer = 5
        self.image = pygame.Surface((10, 4))
        self.image.fill(BULLET_COLOR)
        self.rect = self.image.get_rect(center=pos)

        # Поворачиваем изображение пули по направлению полета
        angle = direction.angle_to(pygame.Vector2(1, 0))  # угол относительно оси X
        self.image = pygame.transform.rotate(self.image, angle)
        self.rect = self.image.get_rect(center=pos)

        self.pos = pygame.Vector2(pos)
        self.vel = direction * speed
        self.level = level
        self.spawn_time = pygame.time.get_ticks()

    def update(self, dt):
        self.pos += self.vel * dt
        self.rect.center = self.pos

        # Удаление если улетела слишком далеко (оптимизация)
        if pygame.time.get_ticks() - self.spawn_time > 2000:
            self.kill()

        # Коллизия со стенами
        if pygame.sprite.spritecollideany(self, self.level.walls):
            self.kill()  # Уничтожить пулю
