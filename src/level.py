import pygame
import json
import os
from src.settings import TILE_SIZE, WALL_COLOR, DOOR_COLOR, LAYER_WALLS, LAYER_FLOOR
from src.sprites.player import Player
from src.sprites.enemy import Enemy
from src.sprites.blood import Blood
from src.sprites.weapon import WeaponDrop
from src.camera import Camera


class Level:
    def __init__(self, level_file):
        self.camera = Camera()

        # Загрузка данных
        if not os.path.exists(level_file):
            level_file = os.path.join(os.getcwd(), level_file)
        if not os.path.exists(level_file):
            base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            level_file = os.path.join(base_path, "assets", "levels", "level_01.json")

        with open(level_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        self.width = data["width"] * TILE_SIZE
        self.height = data["height"] * TILE_SIZE

        # LayeredUpdates для правильного порядка отрисовки
        self.all_sprites = pygame.sprite.LayeredUpdates()

        # Группы для логики коллизий
        self.walls = pygame.sprite.Group()
        self.doors = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        self.items = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()

        # Парсим тайлы
        self._parse_tiles(data["tiles"])

        # Игрок
        spawn = data.get("player_spawn", [320, 320])
        self.player = Player(spawn, self)
        self.all_sprites.add(self.player)

        # Враги
        for enemy_data in data.get("enemies", []):
            pos = enemy_data["pos"]
            route = enemy_data.get("route", [])
            enemy = Enemy(pos, route, self)
            self.enemies.add(enemy)
            self.all_sprites.add(enemy)

        # Оружие
        for weapon_data in data.get("weapons", []):
            w = WeaponDrop(weapon_data["type"], weapon_data["pos"])
            self.items.add(w)
            self.all_sprites.add(w)

    def _parse_tiles(self, tile_map):
        for row_idx, row in enumerate(tile_map):
            for col_idx, char in enumerate(row):
                x = col_idx * TILE_SIZE
                y = row_idx * TILE_SIZE

                if char == '#':
                    wall = Wall(x, y, TILE_SIZE, TILE_SIZE, WALL_COLOR)
                    self.walls.add(wall)
                    self.all_sprites.add(wall)
                elif char == 'D':
                    door = Door(x, y, TILE_SIZE, TILE_SIZE)
                    self.doors.add(door)
                    self.all_sprites.add(door)

    def spawn_blood(self, pos):
        from src.settings import BLOOD_NUM_PARTICLES
        for _ in range(BLOOD_NUM_PARTICLES):
            b = Blood(pos)
            self.all_sprites.add(b)

    def update(self, dt):
        self.all_sprites.update(dt)
        self.camera.update(self.player.pos)

    def draw(self, screen):
        # LayeredUpdates автоматически рисует в правильном порядке
        self.all_sprites.draw(screen)
        for sprite in self.all_sprites:
            screen.blit(sprite.image, self.camera.apply(sprite.rect))


class Wall(pygame.sprite.Sprite):
    def __init__(self, x, y, w, h, color):
        super().__init__()
        self._layer = LAYER_WALLS
        self.image = pygame.Surface((w, h))
        self.image.fill(color)
        self.rect = self.image.get_rect(topleft=(x, y))

    def update(self, dt):
        pass


class Door(pygame.sprite.Sprite):
    def __init__(self, x, y, w, h):
        super().__init__()
        self._layer = LAYER_WALLS
        self.image = pygame.Surface((w, h))
        self.image.fill(DOOR_COLOR)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.is_open = False

    def update(self, dt):
        pass
