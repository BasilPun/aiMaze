class Node:
    def __init__(self,state, parent, action):
        self.state = state
        self.parent = parent
        self.action = action

class StackFrontier():
    def __init__(self):
        self.frontier = []

    def add(self, node):
        self.frontier.append(node)

    def contains_state(self, state):
        return any(node.state == state for node in self.frontier)

    def empty(self):
        return len(self.frontier) == 0
    
    def remove(self):
        if self.empty():
            raise Exception("empty frontier")
        else:
            node = self.frontier[-1]
            # this is stack so we remove the last element
            self.frontier = self.frontier[:-1] #removing the node
            return node # return the removed node
            
class MazeSolver:
    def __init__(self, maze):
        self.maze = maze
        self.height = len(maze)
        self.width = len(maze[0])

    # this function will check all possible neighbors from a given x,y position
    def neighbors(self, state):
        x, y = state
        results = []

        moves = [
            ("up", 0, -1),
            ("down", 0, 1),
            ("left", -1, 0),
            ("right", 1, 0)
        ]

        for action, dx, dy in moves:
            new_x = x + dx
            new_y = y + dy

            if 0 <= new_x <self.width and 0<= new_y < self.height and self.maze[new_y][new_x] == 0:
                results.append((action, (new_x, new_y)))
        
        return results
    
    def dfsMazeSolver(self, start, goal):
        # declaring a start state
        start_node = Node(state = start, parent = None, action = None)
        frontier = StackFrontier()
        frontier.add(start_node)

        # set to keep track of explored states
        explored = set()

        while True:
            # frontier contains possible states to explore. If empty & no goal yet, no solution.
            if frontier.empty():
                raise Exception("no solution")

            # we already visisted this node remove from frontier now.
            node = frontier.remove()
            explored.add(node.state)

            # if we reached the goal, what path did we take?
            if node.state == goal:
                path = []
                while node.parent is not None:
                    path.append(node.state)
                    node = node.parent
                path.reverse()
                return path

            for action, state in self.neighbors(node.state):
                if not frontier.contains_state(state) and state not in explored:
                    child = Node(state=state, parent=node, action=action)
                    frontier.add(child)