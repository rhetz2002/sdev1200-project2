import pygame

from pygame.locals import (
    QUIT
)

import sys

from render import display_setup
from render import sprite_initalise
from render import main_menu_render
from render import game_render
from render import win_render
from render import lose_render

from render import screen_win
from render import screen_lose
from maze import wall_block
from render import screen_start
from player import player
from enemies import mele
from enemies import mage



sprite_list_single = [screen_start, player, screen_win, screen_lose]

sprite_list_group = [wall_block, mele, mage]

sprite_list_single1 = [ player, "player_idel_up_face", "player_attack_down_face",
"player_idel_down_face", screen_start, "enviroment_floor_goal", "player_attack_left_face", 
"player_idel_left_face", "player_attack_right_face", "player_idel_right_face"]

sprite_list_group1 = [ "enemy_mage", "enviroment_wall", "enemy_mele", "enviroment_floor" ]

running = True
menu = True
game = False
lose = False
move_tick = 0
past_chunk = None
walls_curent = None

screen = display_setup()

sprites = sprite_initalise(sprite_list_single, sprite_list_group)

while running: 

    while menu is True:

        for event in pygame.event.get():
                  
            if event.type == pygame.MOUSEBUTTONDOWN:
                           
                if event.button == 1:
                    
                    mouseX, mouseY = event.pos
                
                    if 840 >= mouseX >= 540 and 780 >= mouseY >= 670:
                        
                        menu = False
                                
                        game = True

            
            
            if event.type == QUIT:
                
                pygame.quit()
                sys.exit()

       

        main_menu_render(sprites, screen)

    while game is True:
        
        move_tick, chunkX, chunkY, game, win = sprites['player1'].player_con(move_tick, sprites)

        past_chunk, walls_curent = game_render(sprites, screen, chunkY, chunkX, past_chunk, walls_curent)

        
        if sprites['player1'].hp <= 0:

            game = False

            win = False

            lose = True

               

        for event in pygame.event.get():
            
            if event.type == QUIT:
                
                pygame.quit()
                sys.exit() 
    
    while win is True:

        win_render(sprites, screen)

        for event in pygame.event.get():
            
            if event.type == QUIT:
                
                pygame.quit()
                sys.exit()

    while lose is True:

        lose_render(sprites, screen)

        for event in pygame.event.get():

            if event.type == QUIT:

                pygame.quit()
                sys.exit()
