import sys
import time
import matplotlib.pyplot as plt

from maze import Maze

sys.setrecursionlimit(3000)

rozmiary = [10, 15, 20, 25, 30, 35, 40]
ile_powtorzen = 5

wierzcholki = []
czasy = []

print("Rozmiar | V | Operacje | Czas [ms] | Czas/V^2")
for n in rozmiary:
    v = n * n
    m = Maze(0, 0, n, n, 10, 10, None, 10)

    start = time.perf_counter()
    for _ in range(ile_powtorzen):
        m.solve(stop_at_goal=False)
    czas_ms = ((time.perf_counter() - start) / ile_powtorzen) * 1000

    wierzcholki.append(v)
    czasy.append(czas_ms)
    print(f"{n}x{n} | {v} | {m.operacje} | {czas_ms:.2f} ms | {czas_ms / (v * v):.6f}")

c = czasy[-1] / (wierzcholki[-1] * wierzcholki[-1])
krzywa_v2 = [c * v * v for v in wierzcholki]

plt.plot(wierzcholki, czasy, "o-", label="Zmierzony czas")
plt.plot(wierzcholki, krzywa_v2, "--", label="c * V^2")
plt.xlabel("Liczba wierzcholkow (V)")
plt.ylabel("Czas [ms]")
plt.title("Zlozonosc O(V^2) - Dijkstra")
plt.legend()
plt.grid(True)
plt.show()
