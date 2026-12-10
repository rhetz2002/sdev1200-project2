import heapq
import pygame

# key

# 0 = floor
# 1 = wall
# 2 = mele enemy
# 3 = mage enemy
# 9 = goal
# [[0]] is an empty chunk to keep the list alligned

maze_map = [[[[1,1,1,1,1,1,1,1,1,1,1,1,1,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,0],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,0],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,0],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,1,1,1,1,1,0,0,0,1,1,1,1,1]],
             [[1,1,1,1,1,1,1,1,1,1,1,1,1,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,2,0,1],
              [0,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [0,0,0,0,0,0,0,3,0,0,0,0,0,1],
              [0,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,2,0,0,0,0,0,1],
              [1,1,1,1,1,1,0,0,0,1,1,1,1,1]],
              [[0]]],
            [[[1,1,1,1,1,1,0,0,0,1,1,1,1,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,2,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,0],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,0],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,0],
              [1,0,0,2,0,0,0,0,0,0,2,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,1,1,1,1,1,1,1,1,1,1,1,1,1]],
             [[1,1,1,1,1,1,0,0,0,1,1,1,1,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [0,0,0,0,0,0,0,0,0,0,0,0,0,0],
              [0,0,0,0,0,0,0,3,0,0,0,0,0,0],
              [0,0,0,0,0,0,0,0,0,0,0,0,0,0],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,1,1,1,1,1,0,0,0,1,1,1,1,1]],
             [[1,1,1,1,1,1,1,1,1,1,1,1,1,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [0,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [0,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [0,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,1,1,1,1,1,0,0,0,1,1,1,1,1]]],
            [[[0]],
             [[1,1,1,1,1,1,0,0,0,1,1,1,1,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,0],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,0],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,0],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,1,1,1,1,1,1,1,1,1,1,1,1,1]],
             [[1,1,1,1,1,1,0,0,0,1,1,1,1,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [0,0,0,0,0,0,0,0,0,0,0,0,0,9],
              [0,0,0,0,0,0,0,0,0,0,0,0,0,9],
              [0,0,0,0,0,0,0,0,0,0,0,0,0,9],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,0,0,0,0,0,0,0,0,0,0,0,0,1],
              [1,1,1,1,1,1,1,1,1,1,1,1,1,1]]]]

class win_floor (pygame.sprite.Sprite):

    def __init__(self):

        super().__init__()
        
        self.row = 0

        self.collum = 0
        
        self.image = pygame.image.load('sprites/enviroment_floor_goal.png').convert_alpha()  
        
        self.image = pygame.transform.scale(self.image, (100, 100))

        self.rect = self.image.get_rect()
    

class wall_block (pygame.sprite.Sprite):

    def __init__(self):

        super().__init__()
        
        self.row = 0

        self.collum = 0
        
        self.image = pygame.image.load('sprites/enviroment_wall.png').convert_alpha()  
        
        self.image = pygame.transform.scale(self.image, (100, 100))

        self.rect = self.image.get_rect()

    def wall_location (self, playerX, playerY):

        walls = set()

        room = maze_map[playerY][playerX] 

        for x, row in enumerate(room):               

            for y, tile in enumerate(row):  
                
                if tile == 1: 

                    walls.add((x,y))
    
    def maze_check (self, playerX, playerY, sprites):

        
        sprites['mele_sprite'].empty()
        sprites['mage_sprite'].empty()
        sprites['ball_sprite'].empty()

        wall_tile_store = []
        finish_tile_store = []

        room = maze_map[playerY][playerX]

        for x, row in enumerate(room):

            for y, tile in enumerate(row):

                if tile == 1:

                    wall_tile_store.append((x, y))

                elif tile == 9:

                    finish_tile_store.append((x, y))

                elif tile == 2:

                    
                    enemy = type(sprites['mele1'])()
                    enemy.spawn(x, y, sprites)
                    sprites['mele_sprite'].add(enemy)

                elif tile == 3:

                    enemy = type(sprites['mage1'])()
                    enemy.spawn(x, y, sprites)
                    sprites['mage_sprite'].add(enemy)

        return wall_tile_store, finish_tile_store

    def maze_draw(self, screen, wall, finish):
        
        win_tile = win_floor()

        for x, y in wall:
            self.rect.topleft = (y * 100, x * 100)
            screen.blit(self.image, self.rect)
        
        for x, y in finish:

            win_tile.rect.topleft = (y * 100, x * 100)
            screen.blit(win_tile.image, win_tile.rect)




        
                

    
                    

