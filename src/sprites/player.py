import pygame
from src.settings import PLAYER_SPEED, PLAYER_SIZE, WEAPONS_DATA, LAYER_ACTORS
from src.collision import collide_with_walls
from src.sprites.bullet import Bullet


class Player(pygame.sprite.Sprite):
    def __init__(self, pos, level):
        super().__init__()
        self._layer = LAYER_ACTORS

        # Оригинальный спрайт (треугольник)
        self.original_image = pygame.Surface(PLAYER_SIZE, pygame.SRCALPHA)
        pygame.draw.polygon(self.original_image, (255, 60, 220),
                            [(PLAYER_SIZE[0] // 2, 0), (0, PLAYER_SIZE[1]), (PLAYER_SIZE[0], PLAYER_SIZE[1])])

        self.image = self.original_image
        self.rect = self.image.get_rect(center=pos)
        self.pos = pygame.Vector2(self.rect.center)
        self.vel = pygame.Vector2(0, 0)
        self.level = level

        # Оружие
        self.current_weapon = None
        self.last_shot_time = 0
        self.look_dir = pygame.Vector2(1, 0)

    def get_input(self):
        keys = pygame.key.get_pressed()
        mouse_buttons = pygame.mouse.get_pressed()

        # WASD движение
        move = pygame.Vector2(0, 0)
        if keys[pygame.K_w]: move.y -= 1
        if keys[pygame.K_s]: move.y += 1
        if keys[pygame.K_a]: move.x -= 1
        if keys[pygame.K_d]: move.x += 1

        if move.length() > 0:
            move = move.normalize()
        self.vel = move * PLAYER_SPEED

        # Подбор оружия (Space)
        if keys[pygame.K_SPACE]:
            hits = pygame.sprite.spritecollide(self, self.level.items, True)
            if hits:
                self.current_weapon = hits[0].type
                print(f"Подобрал: {self.current_weapon}")

        # Атака (ЛКМ)
        if mouse_buttons[0] and self.current_weapon:
            self.shoot()

    def shoot(self):
        now = pygame.time.get_ticks()
        if not self.current_weapon:
            return

        cfg = WEAPONS_DATA[self.current_weapon]
        if now - self.last_shot_time > cfg["cooldown"]:
            self.last_shot_time = now

            # Пистолет
            if self.current_weapon == "pistol":
                bullet_dir = self.look_dir.copy()
                bullet = Bullet(self.pos, bullet_dir, cfg["speed"], self.level)
                self.level.bullets.add(bullet)
                self.level.all_sprites.add(bullet)

            # Бита (ближний бой)
            elif self.current_weapon == "bat":
                print("SWING!")
                attack_range = 60
                attack_angle = 120

                for enemy in self.level.enemies:
                    to_enemy = enemy.pos - self.pos
                    dist = to_enemy.length()

                    if dist < attack_range and dist > 0:
                        angle = self.look_dir.angle_to(to_enemy)
                        if abs(angle) < attack_angle / 2:
                            enemy.die()

    def rotate(self):
        mouse_pos = pygame.mouse.get_pos()
        world_mouse = pygame.Vector2(mouse_pos) + self.level.camera.offset
        direction = world_mouse - self.pos
        if direction.length() > 0:
            self.look_dir = direction.normalize()
            angle = direction.angle_to(pygame.Vector2(0, -1))
            self.image = pygame.transform.rotate(self.original_image, angle)
            self.rect = self.image.get_rect(center=self.rect.center)

    def update(self, dt):
        self.get_input()
        self.rotate()

        # Движение + коллизии
        self.pos.x += self.vel.x * dt
        self.rect.centerx = self.pos.x
        collide_with_walls(self, self.level.walls, 'x')

        self.pos.y += self.vel.y * dt
        self.rect.centery = self.pos.y
        collide_with_walls(self, self.level.walls, 'y')

        # Смерть от врагов
        if pygame.sprite.spritecollide(self, self.level.enemies, False):
            print("GAME OVER! Нажми R для рестарта")
            pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_r))
