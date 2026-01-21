import pygame
from src.settings import BG_COLOR
from src.level import Level

class GameplayState:
    def __init__(self, game):
        self.game = game
        self.level = Level("../assets/levels/level_01.json")

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                # Рестарт уровня
                self.level = Level("../assets/levels/level_01.json")

    def update(self, dt):
        self.level.update(dt)

    def render(self, screen):
        screen.fill(BG_COLOR)
        self.level.draw(screen)
