class MazeSolver:
    def __init__(self, maze):
        self.maze = maze
        self.rows = len(maze)
        self.cols = len(maze[0])

    def is_valid(self, x, y):
        return 0 <= x < self.rows and 0 <= y < self.cols and self.maze[x][y] != 1

    def solve_maze(self, x, y, path):
        if x == self.rows - 1 and y == self.cols - 1:
            return path + [(x, y)]
        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nx, ny = x + dx, y + dy
            if self.is_valid(nx, ny) and (nx, ny) not in path:
                result = self.solve_maze(nx, ny, path + [(x, y)])
                if result:
                    return result
        return None

    def find_path(self):
        for i in range(self.rows):
            for j in range(self.cols):
                if self.maze[i][j] == 0:
                    path = self.solve_maze(i, j, [])
                    if path:
                        return path
        return None


def print_maze(maze, path):
    for i in range(len(maze)):
        for j in range(len(maze[i])):
            if (i, j) in path:
                print('P', end=' ')
            elif maze[i][j] == 1:
                print('#', end=' ')
            else:
                print(' ', end=' ')
        print()


maze = [
    [0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 1, 0]
]

solver = MazeSolver(maze)
path = solver.find_path()
print_maze(maze, path)