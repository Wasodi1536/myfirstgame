import pygame
import random
from src.settings import BLOOD_COLOR, LAYER_BLOOD


class Blood(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        # Случайный размер пятна
        size = random.randint(10, 24)
        self.image = pygame.Surface((size, size), pygame.SRCALPHA)

        # Рисуем случайную "кляксу" (несколько кругов)
        for _ in range(3):
            dx = random.randint(0, size // 2)
            dy = random.randint(0, size // 2)
            radius = random.randint(2, size // 2)
            pygame.draw.circle(self.image, BLOOD_COLOR, (size // 2 + dx - size // 4, size // 2 + dy - size // 4),
                               radius)

        self.rect = self.image.get_rect(center=pos)

        # Слегка сдвигаем от центра смерти
        offset = pygame.Vector2(random.uniform(-10, 10), random.uniform(-10, 10))
        self.rect.center += offset

        self._layer = LAYER_BLOOD  # Для LayeredUpdates
