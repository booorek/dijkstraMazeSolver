import heapq
import random
import time

from graphics import Line, Point


class Cell:
    def __init__(self, win):
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self._x1 = None
        self._x2 = None
        self._y1 = None
        self._y2 = None
        self._win = win
        self.visited = False

    def draw(self, x1, y1, x2, y2):
        if self._win is None:
            return
        self._x1 = x1
        self._x2 = x2
        self._y1 = y1
        self._y2 = y2
        if self.has_left_wall:
            line = Line(Point(x1, y1), Point(x1, y2))
            self._win.draw_line(line)
        else:
            line = Line(Point(x1, y1), Point(x1, y2))
            self._win.draw_line(line, "white")
        if self.has_top_wall:
            line = Line(Point(x1, y1), Point(x2, y1))
            self._win.draw_line(line)
        else:
            line = Line(Point(x1, y1), Point(x2, y1))
            self._win.draw_line(line, "white")
        if self.has_right_wall:
            line = Line(Point(x2, y1), Point(x2, y2))
            self._win.draw_line(line)
        else:
            line = Line(Point(x2, y1), Point(x2, y2))
            self._win.draw_line(line, "white")
        if self.has_bottom_wall:
            line = Line(Point(x1, y2), Point(x2, y2))
            self._win.draw_line(line)
        else:
            line = Line(Point(x1, y2), Point(x2, y2))
            self._win.draw_line(line, "white")

    def draw_move(self, to_cell, undo=False):
        if self._win is None:
            return
        half_length = abs(self._x2 - self._x1) // 2
        x_center = half_length + self._x1
        y_center = half_length + self._y1

        half_length2 = abs(to_cell._x2 - to_cell._x1) // 2
        x_center2 = half_length2 + to_cell._x1
        y_center2 = half_length2 + to_cell._y1

        fill_color = "red"
        if undo:
            fill_color = "gray"

        line = Line(Point(x_center, y_center), Point(x_center2, y_center2))
        self._win.draw_line(line, fill_color)


class Maze:
    def __init__(self, x1, y1, num_rows, num_cols, cell_size_x, cell_size_y, win, seed=None):
        if seed:
            random.seed(seed)
        self.x1 = x1
        self.y1 = y1
        self.num_rows = num_rows
        self.num_cols = num_cols
        self.cell_size_x = cell_size_x
        self.cell_size_y = cell_size_y
        self.win = win
        self._cells = None
        self.last_stats = None
        self._create_cell()
        self._break_entrance_and_exit()
        self._break_walls_r(0, 0)
        self._reset_cells_visited()
        self._draw_maze()

    def _create_cell(self):
        self._cells = [[Cell(self.win) for _ in range(self.num_rows)] for _ in range(self.num_cols)]

    def _draw_maze(self):
        for i in range(self.num_cols):
            for j in range(self.num_rows):
                self._draw_cell(i, j, animate=False)
        if self.win is not None:
            self.win.redraw()

    def _draw_cell(self, i, j, animate=True):
        self._cells[i][j].draw(self.x1 + i * self.cell_size_x, self.y1 + j * self.cell_size_y,
                               self.x1 + (i + 1) * self.cell_size_x, self.y1 + (j + 1) * self.cell_size_y)
        if animate:
            self._animate()

    def _animate(self):
        if self.win is None:
            return
        self.win.redraw()
        time.sleep(0.01)

    def _break_entrance_and_exit(self):
        self._cells[0][0].has_top_wall = False
        self._cells[self.num_cols - 1][self.num_rows - 1].has_bottom_wall = False

    def _break_walls_r(self, i, j):
        self._cells[i][j].visited = True
        while 1:
            to_visit = []
            if i > 0 and not self._cells[i - 1][j].visited:
                to_visit.append((i - 1, j))
            if i < self.num_cols - 1 and not self._cells[i + 1][j].visited:
                to_visit.append((i + 1, j))
            if j > 0 and not self._cells[i][j - 1].visited:
                to_visit.append((i, j - 1))
            if j < self.num_rows - 1 and not self._cells[i][j + 1].visited:
                to_visit.append((i, j + 1))

            if not to_visit:
                return

            next_cell = random.choice(to_visit)
            if next_cell[0] == i + 1:
                self._cells[i][j].has_right_wall = False
                self._cells[i + 1][j].has_left_wall = False

            if next_cell[0] == i - 1:
                self._cells[i][j].has_left_wall = False
                self._cells[i - 1][j].has_right_wall = False

            if next_cell[1] == j + 1:
                self._cells[i][j].has_bottom_wall = False
                self._cells[i][j + 1].has_top_wall = False

            if next_cell[1] == j - 1:
                self._cells[i][j].has_top_wall = False
                self._cells[i][j - 1].has_bottom_wall = False

            self._break_walls_r(next_cell[0], next_cell[1])

    def _reset_cells_visited(self):
        for i in range(self.num_cols):
            for j in range(self.num_rows):
                self._cells[i][j].visited = False

    def _to_index(self, i, j):
        return i * self.num_rows + j

    def _to_coords(self, index):
        return index // self.num_rows, index % self.num_rows

    def _build_adjacency_matrix(self):
        num_vertices = self.num_cols * self.num_rows
        matrix = [[None] * num_vertices for _ in range(num_vertices)]

        for i in range(self.num_cols):
            for j in range(self.num_rows):
                u = self._to_index(i, j)
                cell = self._cells[i][j]

                if i > 0 and not cell.has_left_wall:
                    v = self._to_index(i - 1, j)
                    matrix[u][v] = 1
                if i < self.num_cols - 1 and not cell.has_right_wall:
                    v = self._to_index(i + 1, j)
                    matrix[u][v] = 1
                if j > 0 and not cell.has_top_wall:
                    v = self._to_index(i, j - 1)
                    matrix[u][v] = 1
                if j < self.num_rows - 1 and not cell.has_bottom_wall:
                    v = self._to_index(i, j + 1)
                    matrix[u][v] = 1

        return matrix

    def solve(self, stop_at_goal=True):
        return self._solve_dijkstra(stop_at_goal=stop_at_goal)

    def _solve_dijkstra(self, stop_at_goal=True):
        num_vertices = self.num_cols * self.num_rows
        if num_vertices == 0:
            self.last_stats = {"vertices": 0, "visited": 0, "matrix_checks": 0}
            return False

        matrix = self._build_adjacency_matrix()
        start = 0
        goal = num_vertices - 1

        dist = [float("inf")] * num_vertices
        parent = [None] * num_vertices
        visited = [False] * num_vertices

        dist[start] = 0
        pq = [(0, start)]
        visited_count = 0
        matrix_checks = 0

        while pq:
            current_dist, u = heapq.heappop(pq)

            if visited[u]:
                continue
            visited[u] = True
            visited_count += 1

            ui, uj = self._to_coords(u)
            self._cells[ui][uj].visited = True

            if parent[u] is not None:
                pi, pj = self._to_coords(parent[u])
                self._cells[pi][pj].draw_move(self._cells[ui][uj], undo=True)
                self._animate()

            if stop_at_goal and u == goal:
                break

            for v in range(num_vertices):
                matrix_checks += 1
                w = matrix[u][v]
                if w is None:
                    continue
                if w < 0:
                    raise ValueError("Algorytm Dijkstry wymaga nieujemnych wag krawędzi (w >= 0).")

                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    parent[v] = u
                    heapq.heappush(pq, (dist[v], v))

        self.last_stats = {
            "vertices": num_vertices,
            "visited": visited_count,
            "matrix_checks": matrix_checks,
        }

        if dist[goal] == float("inf"):
            return False

        # Odtworzenie najkrótszej ścieżki przy użyciu tablicy rodziców
        path = []
        curr = goal
        while curr is not None:
            path.append(curr)
            curr = parent[curr]
        path.reverse()

        for k in range(len(path) - 1):
            ui, uj = self._to_coords(path[k])
            vi, vj = self._to_coords(path[k + 1])
            self._cells[ui][uj].draw_move(self._cells[vi][vj])
            self._animate()

        return True
