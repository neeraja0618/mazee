import tkinter as tk
import time

# ----------- MAZES -----------

mazes = {
    "Easy": [
        [0,0,0,0],
        [1,1,0,1],
        [0,0,0,0],
        [0,1,1,0]
    ],
    "Medium": [
        [0,1,0,0,0],
        [0,1,0,1,0],
        [0,0,0,1,0],
        [1,1,0,0,0],
        [0,0,0,1,0]
    ],
    "Hard": [
        [0,1,0,0,0],
        [0,1,0,1,0],
        [0,1,0,1,0],
        [0,1,0,1,0],
        [0,0,0,1,0]
    ]
}

CELL_SIZE = 60

# ----------- HILL CLIMBING -----------

def heuristic(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def get_neighbors(pos, maze):
    x, y = pos
    moves = [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]
    valid = []
    for i,j in moves:
        if 0 <= i < len(maze) and 0 <= j < len(maze[0]) and maze[i][j] == 0:
            valid.append((i,j))
    return valid

def hill_climb(maze, start, goal):
    current = start
    path = [current]

    while current != goal:
        neighbors = get_neighbors(current, maze)
        if not neighbors:
            return path, False

        next_node = min(neighbors, key=lambda x: heuristic(x, goal))

        if heuristic(next_node, goal) >= heuristic(current, goal):
            return path, False

        current = next_node
        path.append(current)

    return path, True

# ----------- UI -----------

class MazeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Maze Solver - Hill Climbing")

        self.canvas = tk.Canvas(root, width=400, height=400)
        self.canvas.pack()

        self.selected_maze = "Easy"

        frame = tk.Frame(root)
        frame.pack()

        for name in mazes:
            tk.Button(frame, text=name, command=lambda n=name: self.set_maze(n)).pack(side=tk.LEFT)

        tk.Button(root, text="Solve", command=self.solve).pack()

    def set_maze(self, name):
        self.selected_maze = name
        self.draw_maze()

    def draw_maze(self, path=[]):
        self.canvas.delete("all")
        maze = mazes[self.selected_maze]

        for i in range(len(maze)):
            for j in range(len(maze[0])):
                x1 = j*CELL_SIZE
                y1 = i*CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                color = "white"
                if maze[i][j] == 1:
                    color = "black"
                if (i,j) in path:
                    color = "blue"
                if (i,j) == (0,0):
                    color = "green"
                if (i,j) == (len(maze)-1, len(maze[0])-1):
                    color = "red"

                self.canvas.create_rectangle(x1,y1,x2,y2, fill=color)

        self.root.update()

    def solve(self):
        maze = mazes[self.selected_maze]
        start = (0,0)
        goal = (len(maze)-1, len(maze[0])-1)

        path, success = hill_climb(maze, start, goal)

        for step in path:
            self.draw_maze(path[:path.index(step)+1])
            time.sleep(0.3)

        if not success:
            print("❌ Stuck! Local optimum")

# ----------- RUN -----------

root = tk.Tk()
app = MazeApp(root)
app.draw_maze()
root.mainloop()