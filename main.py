from graphics import Window
from maze import Maze


def main():
    win = Window(800, 600)

    num_cols = 30
    num_rows = 22
    m1 = Maze(25, 25, num_rows, num_cols, 25, 25, win)
    m1.solve()
    win.wait_for_close()


main()
