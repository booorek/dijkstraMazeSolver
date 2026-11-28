import sys
import time
import matplotlib.pyplot as plt

from maze import Maze

sys.setrecursionlimit(3000)

sizes = [10, 15, 20, 25, 30, 35, 40]
num_repeats = 5

vertices = []
times = []

print("Rozmiar | V | Operacje | Czas [ms] | Czas/V^2")
for n in sizes:
    v = n * n
    maze = Maze(0, 0, n, n, 10, 10, None, 10)

    start = time.perf_counter()
    for _ in range(num_repeats):
        maze.solve(stop_at_goal=False)
    time_ms = ((time.perf_counter() - start) / num_repeats) * 1000

    vertices.append(v)
    times.append(time_ms)
    print(f"{n}x{n} | {v} | {maze.operations} | {time_ms:.2f} ms | {time_ms / (v * v):.6f}")

c = times[-1] / (vertices[-1] * vertices[-1])
v2_curve = [c * v * v for v in vertices]

plt.plot(vertices, times, "o-", label="Zmierzony czas")
plt.plot(vertices, v2_curve, "--", label="c * V^2")
plt.xlabel("Liczba wierzcholkow (V)")
plt.ylabel("Czas [ms]")
plt.title("Zlozonosc O(V^2) - Dijkstra")
plt.legend()
plt.grid(True)
plt.show()