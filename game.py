import os
import time
from classes.enemies import Enemy
from classes.player import Player

os.environ['SDL_VIDEO_CENTERED'] = '1'

TILE_SIZE = 48
ROWS = 15
COLS = 30

WIDTH = TILE_SIZE * COLS
HEIGHT = TILE_SIZE * ROWS 
TITLE = 'ALIEN EXPLORATION'

game_state = "menu"
sounds_enable = True

music.play("theme")
music.set_volume(0.2)


player_start = TILE_SIZE, 12 * TILE_SIZE 

player_obj = Player(player_start)

player = Actor(player_obj.IDLE)
player.pos = player_obj.PLAYER_START_POSITION
player.vy = player_obj.X_SPEED_START
player.vx = player_obj.Y_SPEED_START
player.can_move = True
itens_removed = []

superjump = False
superjump_start = 0

mouse_pos = (0, 0)

player_idle_images = player_obj.animation_images_list('player/idle', 'hero', 'idle', 18)
player_walk_right_images = player_obj.animation_images_list('player/movement', 'hero', 'walk_right', 2)
player_walk_left_images = player_obj.animation_images_list('player/movement', 'hero', 'walk_left', 2)

def build(filename, tile_size):
    with open(filename, "r") as f:
        contents = f.read().splitlines()
    
    contents = [c.split(",") for c in contents]
    
    for row in range(len(contents)):
        for col in range(len(contents[0])):
            val = contents[row][col]
            if val.isdigit() or ('-' in str(val)):
                contents[row][col] = int(val)
    
    items = []

    for row in range(len(contents)):
        for col in range(len(contents[0])):
            tile_num = str(contents[row][col]).zfill(4)
            if not '-' in tile_num:
                item = Actor(f"tiles/tile_{tile_num}")
                item.topleft = (tile_size * col, tile_size * row)
                items.append(item)
    return items

hud = build('hud_map.csv', TILE_SIZE)

scenery = build("scenery/scenery.csv", TILE_SIZE)
platforms = build("scenery/plataforms.csv", TILE_SIZE)
items = build("scenery/items.csv", TILE_SIZE)
obstacles = build("scenery/obstacles.csv", TILE_SIZE)

flag = Actor('tiles/tile_0076')

flag.left, flag.bottom = 1 * TILE_SIZE, 5 * TILE_SIZE
flag.frame = 0
flag_images = ['tiles/tile_0076', 'tiles/tile_0077']

enemies_dict = {}

def create_enemy(enemy_name, enemy_tile_left, enemy_tile_bottom, enemy_vx, enemy_type, enemy_moveset, enemy_obj):
    enemy = Actor(f'{enemy_name}')
    
    # Posicionamento baseado no CSV
    enemy.left = enemy_tile_left * TILE_SIZE
    enemy.bottom = enemy_tile_bottom * TILE_SIZE

    enemy.frame = 0
    enemy.vx = enemy_vx
    enemy.direction = 1

    # Centro inicial do inimigo (para calcular a área de patrulha)
    enemy_center_x = enemy.left + (TILE_SIZE // 2)

    # Distância total baseada em N blocos
    distance = enemy_obj.BLOCKS_WALK * TILE_SIZE
    half_distance = distance // 2

    # Agora sim o min e max
    enemy.min_x = enemy_center_x - half_distance
    enemy.max_x = enemy_center_x + half_distance

    # Salvar no dicionário
    num_enemy = 0
    while enemies_dict.get(f'{enemy_type}_{num_enemy}'):
        num_enemy += 1

    enemies_dict[f'{enemy_type}_{num_enemy}'] = {
        'enemy': enemy,
        'moveset': enemy_moveset,
        'object': enemy_obj
    }


pink_worm = Enemy(3, 0.1, 10, 0.1, 'enemies/worm/wormpink')
create_enemy(pink_worm.IDLE, 13, 12, pink_worm.WALK_SPEED, 'wormpink', ['enemies/worm/wormpink', 'enemies/worm/wormpink_move'], pink_worm)

green_worm = Enemy(3, 0.1, 8, 0.1, 'enemies/worm/wormgreen')
create_enemy(green_worm.IDLE, 21, 5, green_worm.WALK_SPEED, 'wormpink', ['enemies/worm/wormgreen', 'enemies/worm/wormgreen_move'], green_worm)

snail = Enemy(2, 0.1, 6, 0.1, 'enemies/snail/snail')
create_enemy(snail.IDLE, 10, 5, snail.WALK_SPEED, 'snail', ['enemies/snail/snail', 'enemies/snail/snail_move'], snail)


enemies = [enemy.get('enemy') for enemy in enemies_dict.values()]

def collision_platform_x():
    platform_left = False
    platform_right = False 
    for tile in platforms:
        if player.colliderect(tile):
            if player.vx < 0:
                player.left = tile.right
                platform_left = True
            elif player.vx > 0:
                player.right = tile.left 
                platform_right = True
    return platform_left, platform_right

def collision_platform_y():
    platform_under = False
    platform_over = False

    for tile in platforms:
        if player.colliderect(tile):
            if player.vy > 0:
                player.bottom = tile.top
                player.vy = 0
                platform_under = True
                
            elif player.vy < 0:
                player.top = tile.bottom 
                player.vy = 0
                platform_over = True

    return platform_under, platform_over

player_idle_frame = 0

def animate_player_idle():
    global player_idle_frame

    if player.vx == 0 and player.vy == 0:
        player_idle_frame = (player_idle_frame + 1) % len(player_idle_images)
        player.image = player_idle_images[player_idle_frame]

clock.schedule_interval(animate_player_idle, player_obj.PLAYER_IDLE_SPEED)

player_walk_frame = 0

def animate_player_walk():
    global player_walk_frame
    if player.vy == 0 and player.vx > 0:
        player_walk_frame = (player_walk_frame + 1) % len(player_walk_right_images)
        player.image = player_walk_right_images[player_walk_frame]

    elif player.vy == 0 and player.vx < 0:
        player_walk_frame = (player_walk_frame + 1) % len(player_walk_left_images)
        player.image = player_walk_left_images[player_walk_frame]

clock.schedule_interval(animate_player_walk, player_obj.PLAYER_WALK_SPEED)


def animate_enemy(enemy, sprite_list):
    original_bottom = enemy.bottom
    
    enemy.frame = (enemy.frame + 1) % len(sprite_list)
    enemy.image = sprite_list[enemy.frame]

    enemy.bottom = original_bottom

def animate_monster():
    for enemy_type, enemy_infos in enemies_dict.items():
        animate_enemy(enemy_infos.get('enemy'), enemy_infos.get('moveset'))

clock.schedule_interval(animate_monster, 0.15)

def move_enemy(enemy):
    enemy.x += enemy.vx * enemy.direction

    if enemy.x > enemy.max_x:
        enemy.x = enemy.max_x
        enemy.direction = -1  

    elif enemy.x < enemy.min_x:
        enemy.x = enemy.min_x
        enemy.direction = 1  

def update_enemies():
    for enemy_info in enemies_dict.values():
        move_enemy(enemy_info.get('enemy'))

def enable_player_movement():
    player.can_move = True

def animate_flag():
    flag.frame = (flag.frame + 1) % len(flag_images)

    flag.image = flag_images[flag.frame]

# Agenda a execução da animação em um dado intervalo de tempo (segundos)
clock.schedule_interval(animate_flag, 0.15)


buttons = [
    {"action": 'start', "label": "Start Game", "x": WIDTH//2 - 200, "y": HEIGHT // 3 + 100, "w": 400, "h": 60},
    {"action": 'change_music', "label": "Deactive Sounds",    "x": WIDTH//2 - 200, "y": HEIGHT // 3 + 200, "w": 400, "h": 60},
    {"action": 'exit', "label": "Exit",       "x": WIDTH//2 - 200, "y": HEIGHT // 3 + 300, "w": 400, "h": 60},
]

def draw_menu():
    screen.clear()

    screen.fill("skyblue")

    title_text = "Alien Exploration"
    title_color = "white"

    screen.draw.text(
        title_text,
        center=(WIDTH // 2, HEIGHT // 3),
        fontsize=64,
        color=title_color,
    )

    for element in hud:
        element.draw()

    for b in buttons:
        screen.draw.filled_rect(
            Rect((b["x"], b["y"]), (b["w"], b["h"])),
            (20, 40, 80)
        )

        screen.draw.rect(
            Rect((b["x"], b["y"]), (b["w"], b["h"])),
            (255, 255, 255)
        )

        screen.draw.text(
            b["label"],
            center=(b["x"] + b["w"] // 2, b["y"] + b["h"] // 2),
            fontsize=40,
            color="white"
        )

def on_mouse_down(pos):
    x_mouse, y_mouse = pos

    global sounds_enable
    global game_state

    for b in buttons:
        if (b["x"] <= x_mouse <= b["x"] + b["w"] and
            b["y"] <= y_mouse <= b["y"] + b["h"]):

            if b["action"] == 'start':
                game_state = 'game'
            elif b["action"] == 'change_music':
                if sounds_enable:
                    music.stop()
                    sounds_enable = False
                    b["label"] = "Active Sounds"
                else:
                    music.play("theme")
                    music.set_volume(0.2)
                    sounds_enable = True
                    b["label"] = "Deactive Sounds"
            elif b["action"] == 'exit':
                exit()

def draw_game():
    update_enemies()

    screen.clear()
    screen.fill("skyblue")
    for element in scenery:
        element.draw()

    for platform in platforms:
        platform.draw()

    for item in items:
        item.draw()

    for obstacle in obstacles:
        obstacle.draw()

    for enemy_info in enemies_dict.values(): 
        enemy_info.get('enemy').draw() 

    player.draw()
    flag.draw()

def draw():
    screen.clear()

    if game_state == 'menu':
        draw_menu()
    else:
        draw_game()
    
def update():
    global superjump
    global superjump_start

    if not player.can_move:
        return
    
    if superjump:
        elapsed = time.time() - superjump_start
        if elapsed >= 3:
            player_obj.JUMP_FORCE += 7  # volta ao normal
            superjump = False
    
    player.vy = player.vy + player_obj.GRAVITY
    player.y = player.y + player.vy 
    platform_under, platform_over = collision_platform_y()

    if keyboard.w or keyboard.space or keyboard.up:
        if platform_under:
            player.vy = player_obj.JUMP_FORCE

        
    player.vx = 0

    if keyboard.a or keyboard.left:
        player.vx = -player_obj.X_SPEED 
    
    if keyboard.d or keyboard.right:
        player.vx = player_obj.X_SPEED 

    player.x = player.x + player.vx

    platform_left, platform_right = collision_platform_x()

    for i in items:
        if player.colliderect(i):
            if i.image == 'tiles/tile_0075':
                if sounds_enable:
                    sounds.buff.play()
                itens_removed.append(i)
                superjump = True
                superjump_start = time.time()
                player_obj.JUMP_FORCE -= 7
                items.remove(i)

    if any(player.colliderect(o) for o in obstacles):
        if sounds_enable:
            sounds.dead.play()
        player.pos = player_obj.PLAYER_START_POSITION
        items.extend(itens_removed)
        itens_removed.clear()
        player_obj.JUMP_FORCE = -16 
        player.can_move = False
        clock.schedule(enable_player_movement, 0.2)

    if any(player.colliderect(e) for e in enemies):
        if sounds_enable:
            sounds.dead.play()
        player.pos = player_obj.PLAYER_START_POSITION
        items.extend(itens_removed)
        itens_removed.clear()
        player_obj.JUMP_FORCE = -16 
        player.can_move = False
        clock.schedule(enable_player_movement, 0.2)

    if player.colliderect(flag):
        if sounds_enable:
            sounds.winner.play()
        player.pos = player_obj.PLAYER_START_POSITION
        player.can_move = False
        clock.schedule(enable_player_movement, 0.2)
        
    if player.left < 0:
        player.left = 0
    
    if player.right > WIDTH:
        player.right = WIDTH


    if player.vy < 0:
        if player.vx >= 0:
            player.image = "player/movement/hero_jump_right"
        else:
            player.image = "player/movement/hero_jump_left"