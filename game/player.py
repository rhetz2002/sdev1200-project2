import pygame
import sys
from pygame.locals import (
    K_w,
    K_s,
    K_a,
    K_d,
    K_LSHIFT,
)
from maze import maze_map


class player(pygame.sprite.Sprite):

    #def __init__(self, lives, health, x, y, image):
    def __init__(self):

        super().__init__()

        def load(name):

            img = pygame.image.load(f'sprites/{name}.png').convert_alpha()
            return pygame.transform.scale(img, (100, 100))

        self.img_up = load('player_idel_up_face')
        self.img_down = load('player_idel_down_face')
        self.img_left = load('player_idel_left_face')
        self.img_right = load('player_idel_right_face')

        self.atk_up = load('player_attack_up_face')
        self.atk_down = load('player_attack_down_face')
        self.atk_left = load('player_attack_left_face')
        self.atk_right = load('player_attack_right_face')

        self.image = self.img_down

        self.offsetX = 0

        self.offsetY = 0

        self.chunkX = 0
        
        self.chunkY = 0

        self.collum = 5

        self.row = 4

        self.rect = self.image.get_rect()

        self.rect.topleft = (self.offsetX + self.row * 100, self.offsetY + self.collum * 100)
        
        self.max_hp = 20

        self.hp = self.max_hp

        self.direction = 0

        self.attack_damage = 3      # enough to kill any enemy in one hit

        self.attack_held = False
    
    def attack(self, sprites):

        # tile the player is facing: 0 = down, 1 = up, 2 = left, 3 = right
        step_row, step_col = ((1, 0), (-1, 0), (0, -1), (0, 1))[self.direction]

        target = (self.collum + step_row, self.row + step_col)

        for group in (sprites['mele_sprite'], sprites['mage_sprite']):

            for enemy in group:

                if (enemy.row, enemy.col) == target:

                    enemy.take_damage(self.attack_damage)

    def player_con(self, move_tick, sprites):

        pressed = pygame.key.get_pressed()

        if pressed[K_w]:
            
            self.image = self.img_up

            self.direction = 1

            if self.collum >= 0.5:

                if move_tick >= 150 and maze_map[self.chunkX][self.chunkY][self.collum -1][self.row]  != 1:
                
                    self.collum -= 1
                
                    move_tick = 0

                    self.direction = 1

                else:

                    move_tick += 1
            
            elif self.collum == 0:

                if move_tick >= 150:

                    self.collum = 8 

                    self.chunkX -= 1        

                    wallpos = sprites['wall_block1'].wall_location(self.chunkX, self.chunkY)

                else:

                    move_tick += 1

        if pressed[K_s]:
            
            self.image = self.img_down

            self.direction = 0

            if self.collum <= 7.5:

                if move_tick >= 150 and maze_map[self.chunkX][self.chunkY][self.collum +1][self.row]  != 1:

                    self.collum += 1

                    move_tick = 0

                    self.direction = 0
                    
                else:

                    move_tick += 1
            
            elif self.collum == 8:
                
                if move_tick >= 150:
                    
                    self.collum = 0 

                    self.chunkX += 1

                    wallpos = sprites['wall_block1'].wall_location(self.chunkX, self.chunkY)

                else:

                    move_tick += 1

        if pressed[K_a]:
            
            self.image = self.img_left

            self.direction = 2

            if self.row >= 0.5:

                if move_tick >= 150 and maze_map[self.chunkX][self.chunkY][self.collum][self.row - 1]  != 1:    
                
                    self.row -= 1

                    move_tick = 0

                    self.direction = 2             

                else:

                    move_tick += 1

            elif self.row == 0:
                
                if move_tick >= 150:

                    self.row = 13 

                    self.chunkY -= 1

                    wallpos = sprites['wall_block1'].wall_location(self.chunkX, self.chunkY)

                else:

                    move_tick += 1       


        if pressed[K_d]:
            
            self.image = self.img_right

            self.direction = 3

            if self.row <= 12.5:

                if move_tick >= 150 and maze_map[self.chunkX][self.chunkY][self.collum][self.row + 1]  != 1:
                
                    self.row += 1

                    move_tick = 0

                    self.direction = 3
                
                else:

                    move_tick += 1

            elif self.row == 13:

                if move_tick >= 150:

                    self.row = 0 

                    self.chunkY += 1

                    wallpos = sprites['wall_block1'].wall_location(self.chunkX, self.chunkY)

                else:

                    move_tick += 1

        # attack once per shift press
        if pressed[K_LSHIFT] and not self.attack_held:

            self.attack(sprites)

        self.attack_held = pressed[K_LSHIFT]

        # sprite follows the facing direction: attack while shift is held, idle otherwise
        idle_images = (self.img_down, self.img_up, self.img_left, self.img_right)

        attack_images = (self.atk_down, self.atk_up, self.atk_left, self.atk_right)

        if pressed[K_LSHIFT]:

            self.image = attack_images[self.direction]

        else:

            self.image = idle_images[self.direction]

        if maze_map[self.chunkX][self.chunkY][self.collum][self.row] == 9:
            win = True
            game = False

        else:

            win = False
            game = True

        self.rect.topleft = (self.offsetX + self.row * 100, self.offsetY + self.collum * 100)
        return move_tick, self.chunkX, self.chunkY, game, win

    #def damage(self):

    #    self.hp -= 1

     #   if self.hp <= 0:

     #       gameover = True

      #      return gameover 