"""Simulación de Quantum Annealing (Ising Transversal vía Suzuki-Trotter) para Max-Cut."""

from __future__ import annotations

import math
import random
from typing import List, Tuple

Edge = Tuple[int, int]


def maxcut_ising_energy(spins: List[int], edges: List[Edge]) -> float:
    """Energía de Ising H_P = sum_{(u,v)} s_u * s_v (minimizarla maximiza el corte)."""
    return float(sum(spins[u] * spins[v] for u, v in edges))


def cut_value(spins: List[int], edges: List[Edge]) -> int:
    return sum(1 for u, v in edges if spins[u] != spins[v])


def simulated_quantum_annealing(
    num_nodes: int = 4,
    edges: List[Edge] | None = None,
    trotter_slices: int = 8,
    sweeps: int = 250,
    seed: int = 42,
) -> Tuple[List[int], int]:
    """
    Simula Quantum Annealing (Path-Integral Monte Carlo) acoplando M copias
    (Trotter slices) mientras el campo transversal Gamma decrece hacia 0.
    """
    if edges is None:
        edges = [(0, 1), (1, 2), (2, 3), (3, 0)]

    rng = random.Random(seed)
    temp = 0.25
    beta = 1.0 / temp
    slices = [[rng.choice([-1, 1]) for _ in range(num_nodes)] for _ in range(trotter_slices)]

    adj: List[List[int]] = [[] for _ in range(num_nodes)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    for step in range(sweeps):
        progress = step / max(1, sweeps - 1)
        gamma = 2.5 * (1.0 - progress) + 1e-4
        j_perp = -0.5 * temp * math.log(math.tanh(beta * gamma / trotter_slices))

        for m in range(trotter_slices):
            m_prev = (m - 1) % trotter_slices
            m_next = (m + 1) % trotter_slices
            for i in range(num_nodes):
                s = slices[m][i]
                delta_classical = -2.0 * s * sum(slices[m][nbr] for nbr in adj[i]) / trotter_slices
                delta_quantum = 2.0 * j_perp * s * (slices[m_prev][i] + slices[m_next][i])
                delta_e = delta_classical + delta_quantum
                if delta_e <= 0 or rng.random() < math.exp(-beta * delta_e):
                    slices[m][i] = -s

    best_slice = max(slices, key=lambda sp: cut_value(sp, edges))
    return best_slice, cut_value(best_slice, edges)


if __name__ == "__main__":
    spins, best_cut = simulated_quantum_annealing()
    print(f"Quantum Annealing mejor corte: {best_cut} (óptimo = 4)")
    print(f"Configuración de espines: {spins}")
