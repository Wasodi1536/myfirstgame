import pygame
from src.settings import WIDTH, HEIGHT

class Camera:
    def __init__(self):
        self.offset = pygame.Vector2(0, 0)

    def update(self, target_pos):
        """Центрирует камеру на target_pos (позиция игрока)"""
        self.offset.x = target_pos[0] - WIDTH // 2
        self.offset.y = target_pos[1] - HEIGHT // 2

    def apply(self, rect):
        """Возвращает новый Rect со смещением камеры"""
        return rect.move(-self.offset.x, -self.offset.y)
