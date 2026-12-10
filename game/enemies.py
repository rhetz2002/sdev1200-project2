import pygame
from maze import maze_map
from maze import wall_block
from algorithm import algorithm


def load_sprite(path):

    image = pygame.image.load(path).convert_alpha()

    return pygame.transform.scale(image, (100, 100))


class has_health:

    MAX_HP = 1

    def init_health(self):

        self.max_hp = self.MAX_HP

        self.hp = self.max_hp

    def take_damage(self, amount=1):

        self.hp -= amount

        if self.hp <= 0:
            self.kill()


class chaser(has_health, pygame.sprite.Sprite):

    MOVE_DELAY = 200      
    STOP_ADJACENT = True    

    def __init__(self, image):

        super().__init__()

        self.image = image

        self.rect = self.image.get_rect()

        self.row = None

        self.col = None

        self.move = 0

        self.init_health()

    def spawn(self, x, y, sprites=None):

        self.rect.topleft = (y * 100, x * 100)

        self.row = x

        self.col = y

        self.move = 0

    def update(self, chunkX, chunkY, playerX, playerY):

        if self.row is None:
            return

        
        self.move += 1

        if self.move < self.MOVE_DELAY:
            return

        self.move = 0

        goal = (playerY, playerX)

        path = algorithm(maze_map[chunkX][chunkY], (self.row, self.col), goal)

        if path and (not self.STOP_ADJACENT or path[0] != goal):
            self.row, self.col = path[0]
            self.rect.topleft = (self.col * 100, self.row * 100)


class mele(chaser):

    MAX_HP = 3

    ATTACK_DELAY = 300   
    DAMAGE = 1

    def __init__(self):

        super().__init__(load_sprite('sprites/enemy_mele.png'))

        self.cooldown = 0

    def update(self, chunkX, chunkY, playerX, playerY):

        super().update(chunkX, chunkY, playerX, playerY)

        if self.cooldown > 0:
            self.cooldown -= 1

    def can_hit(self, player_row, player_col):

        if self.row is None or self.cooldown > 0:
            return False

        if abs(self.row - player_row) + abs(self.col - player_col) <= 1:

            self.cooldown = self.ATTACK_DELAY

            return True

        return False

    def atk(self):

        bullet = orange_bullet()

        bullet.fire(self.rect.x, self.rect.y)

        return bullet


class ball(chaser):

    MOVE_DELAY = 100        

    def __init__(self):

        image = pygame.Surface((100, 100), pygame.SRCALPHA)

        pygame.draw.circle(image, (255, 140, 0), (50, 50), 18)

        super().__init__(image)

        self.path = []

    def aim(self, room, goal):

        self.path = algorithm(room, (self.row, self.col), goal) or []

    def update(self, chunkX, chunkY, playerX, playerY):

        if self.row is None:
            return

        self.move += 1

        if self.move < self.MOVE_DELAY:
            return

        self.move = 0


        if not self.path:
            self.kill()
            return

        self.row, self.col = self.path.pop(0)
        self.rect.topleft = (self.col * 100, self.row * 100)


class mage(has_health, pygame.sprite.Sprite):
    

    SHOOT_DELAY = 900       # frames between shots

    MAX_HP = 2

    def __init__(self):

        super().__init__()

        self.image = load_sprite('sprites/enemy_mage.png')

        self.rect = self.image.get_rect()

        self.row = None

        self.col = None

        self.shoot_timer = 0

        self.init_health()

    def spawn(self, x, y, sprites=None):

        self.rect.topleft = (y * 100, x * 100)

        self.row = x

        self.col = y

        self.shoot_timer = 0

    def update(self, chunkX, chunkY, playerX, playerY, balls):

        if self.row is None:
            return

        self.shoot_timer += 1

        if self.shoot_timer >= self.SHOOT_DELAY:

            self.shoot_timer = 0

            shot = ball()

            shot.spawn(self.row, self.col)

            shot.aim(maze_map[chunkX][chunkY], (playerY, playerX))

            if shot.path:
                balls.add(shot)
