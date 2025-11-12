from collections import deque
from algorithims.dfs import MazeSolver, Node

class QueueFrontier:
    def __init__(self):
        self.frontier = deque()

    def add(self, node):
        self.frontier.append(node)  # enqueue (add to right end)

    def contains_state(self, state):
        return any(node.state == state for node in self.frontier)

    def empty(self):
        return len(self.frontier) == 0

    def remove(self):
        if self.empty():
            raise Exception("empty frontier")
        else:
            return self.frontier.popleft()  # dequeue (remove from left end)

class BFSMazeSolver(MazeSolver):
    def solve(self, start, goal):
        start_node = Node(state=start, parent=None, action=None)
        frontier = QueueFrontier()
        frontier.add(start_node)
        explored = set()

        while True:
            if frontier.empty():
                raise Exception("no solution")

            node = frontier.remove()
            explored.add(node.state)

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
