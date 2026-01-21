import pygame
from src.settings import WEAPONS_DATA

class WeaponDrop(pygame.sprite.Sprite):
    def __init__(self, w_type, pos):
        self._layer = 2
        super().__init__()
        self.type = w_type
        # Создаем простую заглушку-картинку
        color = WEAPONS_DATA[w_type]["image_color"]
        self.image = pygame.Surface((24, 10))
        self.image.fill(color)
        self.rect = self.image.get_rect(center=pos)
