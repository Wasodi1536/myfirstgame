import pygame


def collide_with_walls(sprite, group, axis):
    """
    Проверяет коллизию sprite с group по оси (axis = 'x' или 'y')
    и возвращает sprite на позицию до коллизии [web:36]
    """
    hits = pygame.sprite.spritecollide(sprite, group, False)
    if hits:
        if axis == 'x':
            if sprite.vel.x > 0:  # двигался вправо
                sprite.pos.x = hits[0].rect.left - sprite.rect.width / 2
            elif sprite.vel.x < 0:  # влево
                sprite.pos.x = hits[0].rect.right + sprite.rect.width / 2
            sprite.rect.centerx = sprite.pos.x

        elif axis == 'y':
            if sprite.vel.y > 0:  # вниз
                sprite.pos.y = hits[0].rect.top - sprite.rect.height / 2
            elif sprite.vel.y < 0:  # вверх
                sprite.pos.y = hits[0].rect.bottom + sprite.rect.height / 2
            sprite.rect.centery = sprite.pos.y
