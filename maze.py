import random

class Maze:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = [[1 for _ in range(width)] for _ in range (height)]
        self.generate()
        self.set_endpoint()

    def generate(self):
        def carve_passages_from(x,y):
            self.grid[y][x] = 0 #set starting cell
            #possible directions path can be carved
            directions = [(2, 0), (-2, 0), (0, 2), (0, -2)] 
            random.shuffle(directions)

            for dx, dy in directions:
                nx, ny = x + dx, y + dy #new cell coordinates after randomly picking direction
                # if they are within the bounds and unvisited
                if 0 <= nx < self.width and 0 <= ny < self.height and self.grid[ny][nx] == 1:
                    self.grid[y + dy // 2][x + dx // 2] = 0 #carve passage for 2 cells as we are taking 2 steps
                    carve_passages_from(nx, ny)
                    # stops recursion when all neighbours are visited (no more 2 cell jumps possible)
        
        carve_passages_from(1,1) #start generation from 1,1

    def get_grid(self):
        return self.grid
    
    def set_endpoint(self):

        valid_positions = []

        for x in range(self.width):
            for y in range(self.height):
                if self.grid[y][x] == 0:
                    #skipping the first quarter of the maze to ensure endpoint
                    if not(0 <= x < self.width // 2 and 0 <= y < self.height // 2):
                        valid_positions.append((x, y))

        if valid_positions:
            self.endpoint = random.choice(valid_positions)



        #self.grid[self.height - 2][self.width - 2] = 0  # Set bottom-right corner as endpoint

    def get_endpoint(self):
        return (self.endpoint[0], self.endpoint[1])