"""QAOA (Quantum Approximate Optimization Algorithm) para Max-Cut."""

from __future__ import annotations

import math
from typing import Dict, List, Tuple

from qsim import StateVector

Edge = Tuple[int, int]


def maxcut_hamiltonian(edges: List[Edge]) -> List[Tuple[float, Dict[int, str]]]:
    """Construye H_C = sum_{(u,v)} 0.5 * (I - Z_u Z_v)."""
    terms: List[Tuple[float, Dict[int, str]]] = []
    for u, v in edges:
        terms.append((0.5, {}))
        terms.append((-0.5, {u: "Z", v: "Z"}))
    return terms


def qaoa_circuit(
    num_qubits: int,
    edges: List[Edge],
    gammas: List[float],
    betas: List[float],
) -> StateVector:
    sv = StateVector(num_qubits)
    for q in range(num_qubits):
        sv.h(q)

    for gamma, beta in zip(gammas, betas):
        for u, v in edges:
            sv.rzz(u, v, -gamma)
        for q in range(num_qubits):
            sv.rx(q, 2.0 * beta)
    return sv


def expected_cut(
    num_qubits: int,
    edges: List[Edge],
    gammas: List[float],
    betas: List[float],
) -> float:
    sv = qaoa_circuit(num_qubits, edges, gammas, betas)
    return sv.expectation_hamiltonian(maxcut_hamiltonian(edges))


def run_qaoa_maxcut(
    num_qubits: int = 4,
    edges: List[Edge] | None = None,
    p: int = 2,
    steps: int = 120,
    lr: float = 0.04,
) -> Tuple[List[float], List[float], float, str, float]:
    if edges is None:
        # Ciclo de 4 nodos (corte máximo óptimo = 4)
        edges = [(0, 1), (1, 2), (2, 3), (3, 0)]

    # Inicialización tipo rampa adiabática (evita simetrías entre capas)
    gammas_init = [0.2 + 0.5 * (k / max(1, p - 1)) for k in range(p)]
    betas_init = [0.7 - 0.4 * (k / max(1, p - 1)) for k in range(p)]
    params = gammas_init + betas_init

    def objective(vec: List[float]) -> float:
        return expected_cut(num_qubits, edges, vec[:p], vec[p:])

    eps = 1e-3
    for _ in range(steps):
        base = objective(params)
        grad: List[float] = []
        for i in range(len(params)):
            trial = params.copy()
            trial[i] += eps
            grad.append((objective(trial) - base) / eps)
        # Ascenso de gradiente para maximizar el corte esperado
        params = [v + lr * g for v, g in zip(params, grad)]

    gammas, betas = params[:p], params[p:]
    final_sv = qaoa_circuit(num_qubits, edges, gammas, betas)
    best_bits, best_prob = final_sv.most_probable_bitstring()
    return gammas, betas, expected_cut(num_qubits, edges, gammas, betas), best_bits, best_prob


if __name__ == "__main__":
    g, b, exp_val, bits, prob = run_qaoa_maxcut()
    print(f"QAOA Max-Cut esperado: {exp_val:.4f} (óptimo = 4.0)")
    print(f"Bitstring más probable: {bits} (prob={prob:.4f})")
