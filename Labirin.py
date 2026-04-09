import pygame
import sys
import random

pygame.init()

WIDTH, HEIGHT = 600, 600
TILE = 30

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Labirin Multi Musuh")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 30)

maze = [
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
[1,0,1,1,1,0,1,1,0,1,0,0,1,0,0,0,1,1,0,1],
[1,0,1,1,1,0,0,0,0,1,0,0,1,0,1,0,0,0,0,1],
[1,0,0,0,0,0,1,0,0,0,0,1,0,0,0,1,0,1,0,1],
[1,0,1,0,1,0,0,0,1,0,0,0,0,1,1,1,0,0,1,1],
[1,0,0,0,0,1,0,1,1,0,1,0,0,0,0,1,0,0,0,1],
[1,0,0,1,0,0,0,0,0,0,0,0,1,1,0,0,0,1,0,1],
[1,0,1,0,1,0,1,0,1,1,0,1,0,0,0,1,1,1,0,1],
[1,0,1,0,1,0,0,0,0,1,0,0,1,0,1,0,0,0,0,1],
[1,0,0,0,1,0,1,1,0,1,0,0,0,0,0,0,0,1,0,1],
[1,0,1,0,0,0,1,1,0,0,1,0,1,0,0,1,1,1,0,1],
[1,0,0,0,1,0,0,0,0,1,0,0,0,0,1,1,1,1,0,1],
[1,0,1,0,1,0,1,1,0,0,0,1,0,0,0,1,1,1,0,1],
[1,0,1,0,0,0,0,0,1,1,0,0,0,1,0,1,1,1,0,1],
[1,0,0,0,1,0,1,0,0,0,1,1,1,1,0,0,0,0,2,1],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]

# Player
start_x, start_y = 1, 1
player_x, player_y = start_x, start_y

# Banyak musuh
enemies = [
    [10,10],
    [5,5],
    [15,10]
]

lives = 3

def draw_maze():
    for y in range(len(maze)):
        for x in range(len(maze[y])):
            rect = pygame.Rect(x*TILE, y*TILE, TILE, TILE)
            if maze[y][x] == 1:
                pygame.draw.rect(screen, BLACK, rect)
            elif maze[y][x] == 2:
                pygame.draw.rect(screen, GREEN, rect)

def move_player(dx, dy):
    global player_x, player_y
    if maze[player_y + dy][player_x + dx] != 1:
        player_x += dx
        player_y += dy

def move_enemies():
    ENEMY: list[int]
    for ENEMY in enemies:
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        random.shuffle(directions)

        for dx, dy in directions:
            new_x = ENEMY[0] + dx
            new_y = ENEMY[1] + dy

            if maze[new_y][new_x] != 1:
                ENEMY[0] = new_x
                ENEMY[1] = new_y
                break

while True:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                move_player(0,-1)
            if event.key == pygame.K_DOWN:
                move_player(0,1)
            if event.key == pygame.K_LEFT:
                move_player(-1,0)
            if event.key == pygame.K_RIGHT:
                move_player(1,0)

    move_enemies()

    draw_maze()

    pygame.draw.rect(screen, BLUE, (player_x*TILE, player_y*TILE, TILE, TILE))

    for enemy in enemies:
        pygame.draw.rect(screen, RED, (enemy[0]*TILE, enemy[1]*TILE, TILE, TILE))

    for enemy in enemies:
        if player_x == enemy[0] and player_y == enemy[1]:
            lives -= 1
            print("Kena musuh! Sisa nyawa:", lives)

            player_x, player_y = start_x, start_y

            enemies = [[10,10],[5,5],[15,10]]

            pygame.time.delay(500)

            if lives <= 0:
                print("Game Over!")
                pygame.quit()
                sys.exit()

    if maze[player_y][player_x] == 2:
        print("Menang!")
        pygame.quit()
        sys.exit()

    # UI
    text = font.render(f"Nyawa: {lives}", True, (0,0,0))
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(11)