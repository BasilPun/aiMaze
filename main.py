import pygame
import sys
from maze import Maze
from algorithims.dfs import MazeSolver
from algorithims.bfs import BFSMazeSolver

pygame.init()

CELL_SIZE = 30
MAZE_WIDTH = 20
MAZE_HEIGHT = 20

# 2 * WIDTH to show both AI and human doing maze
SCREEN_WIDTH = CELL_SIZE * MAZE_WIDTH * 2 
SCREEN_HEIGHT = CELL_SIZE * MAZE_HEIGHT

#Color constants
WHITE = (255, 255, 255)
GRAY = (100, 100, 100)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Maze Solver: AI vs Human")

clock = pygame.time.Clock()

def draw_grid():
    for y in range(MAZE_HEIGHT):
        for x in range(MAZE_WIDTH * 2):  # double width since there are 2 mazes
            rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, GRAY, rect, 1)

def screenDivider():
    # Draw dividing line between player and AI side
    pygame.draw.line(screen, RED, (SCREEN_WIDTH // 2, 0), (SCREEN_WIDTH // 2, SCREEN_HEIGHT), 3)

def draw_maze(maze, offset_x = 0):
    for y in range(len(maze)):
        for x in range(len(maze[0])):
            rect = pygame.Rect(offset_x + x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            #white for path, black for wall
            if maze[y][x] == 0:
                color = WHITE
            else:
                color = BLACK
            pygame.draw.rect(screen, color, rect)

def movingRight(player_x, player_y, maze):
    if player_x + 1 < len(maze[0]) and maze[player_y][player_x + 1] == 0:
        player_x += 1
    return player_x, player_y
def movingLeft(player_x, player_y, maze):
    if player_x - 1 >= 0 and maze[player_y][player_x - 1] == 0:
        player_x -= 1
    return player_x, player_y
def movingUp(player_x, player_y, maze):
    if player_y - 1 >= 0 and maze[player_y - 1][player_x] == 0:
        player_y -= 1
    return player_x, player_y
def movingDown(player_x, player_y, maze):
    if player_y + 1 < len(maze) and maze[player_y + 1][player_x] == 0:
        player_y += 1
    return player_x, player_y

def move_player(player_x, player_y, keys, maze):
    height = len(maze)
    width = len(maze[0])
    debounce_delay = 100
    moved = False
        # Move Right (D)
    if keys[pygame.K_d]:
        player_x, player_y = movingRight(player_x, player_y, maze)
        moved = True

    # Move Left (A)
    if keys[pygame.K_a]:
        player_x, player_y = movingLeft(player_x, player_y, maze)
        moved = True
    # Move Up (W)
    if keys[pygame.K_w]:
        player_x, player_y = movingUp(player_x, player_y, maze)
        moved = True

    # Move Down (S)
    if keys[pygame.K_s]:
        player_x, player_y = movingDown(player_x, player_y, maze)
        moved = True

    if moved:
        pygame.time.wait(debounce_delay)

    return player_x, player_y


def main():
    running = True
    reset = True
    PLAYER_COLOR = (0, 255, 0)
    player_x, player_y = 1, 1
    while running:
        if reset == True:
            maze_obj = Maze(MAZE_WIDTH, MAZE_HEIGHT) #generate new Maze
            maze = maze_obj.get_grid() # get 2d array representation of maze

            solver = MazeSolver(maze)
            start = (1, 1)
            goal_x, goal_y = maze_obj.get_endpoint()
            goal = (goal_x, goal_y)
            #ai_path = solver.dfsMazeSolver(start, goal)
            ai_path = BFSMazeSolver(maze).solve(start, goal)
            ai_step = 0

            reset = False 

        screen.fill(GRAY)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    reset = True
                    player_x, player_y = 1, 1
       
        keys = pygame.key.get_pressed()
        player_x, player_y = move_player(player_x, player_y, keys, maze)

        # drawing
        screenDivider()
        draw_grid()
        #Draw maze on both halves
        draw_maze(maze, offset_x=0)
        # off set by half the screen so that AI can use this side
        draw_maze(maze, offset_x=SCREEN_WIDTH // 2)
        pygame.draw.rect(
            screen,
            PLAYER_COLOR,
            pygame.Rect(player_x * CELL_SIZE, player_y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        )

        # Draw AI path progress
        for i in range(ai_step):
            x, y = ai_path[i]
            pygame.draw.rect(
                screen,
                (0, 255, 255),
                pygame.Rect(SCREEN_WIDTH // 2 + x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            )

        if ai_step < len(ai_path) - 1:
            ai_step += 1


        # Draw endpoint
        end_x, end_y = maze_obj.get_endpoint()
        pygame.draw.rect(
            screen,
            BLUE,
            pygame.Rect(end_x * CELL_SIZE, end_y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        )

        #draw ai endpoint
        pygame.draw.rect(
            screen,
            BLUE,
            pygame.Rect(SCREEN_WIDTH // 2 + end_x * CELL_SIZE, end_y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        )

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

    
if __name__ == "__main__":
    main()