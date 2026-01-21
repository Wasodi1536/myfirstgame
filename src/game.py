import pygame
from src.settings import WIDTH, HEIGHT, FPS
from src.states import GameplayState

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Neon Top-Down (prototype)")
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = GameplayState(self)

    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0  # tick() вызывается каждый кадр [web:24]
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                self.state.handle_event(event)

            self.state.update(dt)
            self.state.render(self.screen)
            pygame.display.flip()
