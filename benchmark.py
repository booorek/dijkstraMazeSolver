import sys
import time
import matplotlib.pyplot as plt

from maze import Maze

SIZES = [10, 15, 20, 25, 30, 35, 40]
REPEATS = 10


def run_benchmark():
    sys.setrecursionlimit(3000)
    results = []

    print(f"{'Rozmiar':<8} | {'V':>5} | {'Operacje':>9} | {'Czas [ms]':>9} | {'T(V)/V^2 [ns]':>13}")
    print("-" * 56)

    for side in SIZES:
        v = side * side
        m = Maze(0, 0, side, side, 10, 10, None, 10)
        m.solve(stop_at_goal=False)

        start = time.perf_counter()
        for _ in range(REPEATS):
            m.solve(stop_at_goal=False)
        elapsed = (time.perf_counter() - start) / REPEATS

        ops = m.last_stats["matrix_checks"]
        ms = elapsed * 1000
        ratio = (elapsed * 1e9) / (v * v)

        results.append((v, ms))
        size_name = f"{side}x{side}"
        print(f"{size_name:<8} | {v:>5} | {ops:>9} | {ms:>9.2f} | {ratio:>13.2f}")

    return results


def draw_chart(results):
    vs = [r[0] for r in results]
    ts = [r[1] for r in results]
    c = sum(ts) / sum(v * v for v in vs)
    fit_ts = [c * v * v for v in vs]

    plt.plot(vs, ts, "o-", label="Pomiar T(V)")
    plt.plot(vs, fit_ts, "--", label="c*V^2")
    plt.xlabel("Liczba wierzcholkow V")
    plt.ylabel("Czas ms")
    plt.grid(True)
    plt.legend()
    plt.show()


if __name__ == "__main__":
    data = run_benchmark()
    draw_chart(data)
