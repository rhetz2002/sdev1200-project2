import pygame
from maze import wall_block



class screen_start(pygame.sprite.Sprite):
    
    def __init__(self):
        
        super().__init__()
        
        self.image = pygame.image.load('sprites/screen_start.png').convert_alpha()
        
        self.rect = self.image.get_rect()

        self.rect = self.image.get_rect(center=(700, 450))

class screen_lose(pygame.sprite.Sprite):

    def __init__(self):

        super().__init__()

        self.image = pygame.image.load('sprites/screen_lose.png').convert_alpha()

        self.rect = self.image.get_rect(center=(700, 450))

class screen_win(pygame.sprite.Sprite):
    
    def __init__(self):
        
        super().__init__()
        
        self.image = pygame.image.load('sprites/screen_WIN.png').convert_alpha()
        
        self.rect = self.image.get_rect()

        self.rect = self.image.get_rect(center=(700, 450))


def display_setup():

    width = 1400
    height = 900
    screen = pygame.display.set_mode((width, height))
    return screen

def sprite_initalise(sprite_list_single, sprite_list_group):

    sprites = {}

    for item in sprite_list_single:

        name = item.__name__
        
        sprites[f'{name}1'] = item()

        sprites[f'{name}_sprite'] = pygame.sprite.GroupSingle()

        sprites[f'{name}_sprite'].add(sprites[f'{name}1'])

    for item in sprite_list_group:

        name = item.__name__
    
        sprites[f'{name}1'] = item()
    
        sprites[f'{name}_sprite'] = pygame.sprite.Group()
    
        sprites[f'{name}_sprite'].add(sprites[f'{name}1'])

    sprites['ball_sprite'] = pygame.sprite.Group()

    return sprites



def main_menu_render(sprites, screen):

    sprites['screen_start_sprite'].draw(screen) 
        
    pygame.display.flip() 

def draw_health_bar(screen, hp, max_hp):


    x, y, width, height = 20, 860, 300, 24

    fill = int(width * max(0, hp) / max_hp)

    pygame.draw.rect(screen, (90, 0, 0), (x, y, width, height))

    pygame.draw.rect(screen, (0, 200, 0), (x, y, fill, height))

    pygame.draw.rect(screen, (255, 255, 255), (x, y, width, height), 3)



def game_render(sprites, screen, x, y, chunk, walls_curent):

    screen.fill((255, 255, 255))

    player = sprites['player1']

    past_chunk = (player.chunkX, player.chunkY)

  
    if past_chunk != chunk or walls_curent is None:

        walls_curent = sprites['wall_block1'].maze_check(player.chunkY, player.chunkX, sprites)

    walls, finish = walls_curent

    sprites['mele_sprite'].update(player.chunkX, player.chunkY, player.row, player.collum)

    sprites['mage_sprite'].update(player.chunkX, player.chunkY, player.row, player.collum, sprites['ball_sprite'])

    sprites['ball_sprite'].update(player.chunkX, player.chunkY, player.row, player.collum)


    for enemy in sprites['mele_sprite']:

        if enemy.can_hit(player.collum, player.row):

            player.hp = max(0, player.hp - enemy.DAMAGE)


    for shot in sprites['ball_sprite']:

        if (shot.row, shot.col) == (player.collum, player.row):

            player.hp = max(0, player.hp - 1)

            shot.kill()

    sprites['wall_block1'].maze_draw(screen, walls, finish)

    sprites['mele_sprite'].draw(screen)

    sprites['mage_sprite'].draw(screen)

    sprites['ball_sprite'].draw(screen)

    sprites['player_sprite'].draw(screen)

    draw_health_bar(screen, player.hp, player.max_hp)

    pygame.display.flip()

    return past_chunk, walls_curent

def win_render(sprites, screen):

    sprites['screen_win_sprite'].draw(screen) 
        
    pygame.display.flip()

def lose_render(sprites, screen):

    sprites['screen_lose_sprite'].draw(screen)

    pygame.display.flip()
