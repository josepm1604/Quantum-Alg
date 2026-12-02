"""VQE (Variational Quantum Eigensolver) en Python puro."""

from __future__ import annotations

import math
from typing import Callable, Dict, List, Tuple

from qsim import StateVector


# Hamiltoniano efectivo de 2 qubits tipo H2 (energía exacta mínima ~ -1.857 Ha)
H2_HAMILTONIAN: List[Tuple[float, Dict[int, str]]] = [
    (-1.0523732, {}),
    (0.3979374, {0: "Z"}),
    (-0.3979374, {1: "Z"}),
    (-0.0112801, {0: "Z", 1: "Z"}),
    (0.1809312, {0: "X", 1: "X"}),
]


def prepare_ansatz(params: List[float]) -> StateVector:
    """Hardware-Efficient Ansatz de 2 qubits con 4 parámetros."""
    sv = StateVector(2)
    sv.ry(0, params[0])
    sv.ry(1, params[1])
    sv.cnot(0, 1)
    sv.ry(0, params[2])
    sv.ry(1, params[3])
    return sv


def vqe_energy(
    params: List[float],
    hamiltonian: List[Tuple[float, Dict[int, str]]] = H2_HAMILTONIAN,
) -> float:
    sv = prepare_ansatz(params)
    return sv.expectation_hamiltonian(hamiltonian)


def parameter_shift_gradient(
    fn: Callable[[List[float]], float],
    params: List[float],
) -> List[float]:
    """Calcula el gradiente exacto usando la regla del parameter-shift."""
    grad: List[float] = []
    shift = math.pi / 2.0
    for i in range(len(params)):
        p_plus = params.copy()
        p_minus = params.copy()
        p_plus[i] += shift
        p_minus[i] -= shift
        grad.append(0.5 * (fn(p_plus) - fn(p_minus)))
    return grad


def run_vqe(
    steps: int = 80,
    lr: float = 0.25,
    initial_params: List[float] | None = None,
) -> Tuple[List[float], float]:
    params = initial_params.copy() if initial_params is not None else [0.2, 0.3, -0.2, 0.4]
    for _ in range(steps):
        grad = parameter_shift_gradient(vqe_energy, params)
        params = [p - lr * g for p, g in zip(params, grad)]
    return params, vqe_energy(params)


if __name__ == "__main__":
    opt_params, min_energy = run_vqe()
    print(f"VQE Energía mínima encontrada: {min_energy:.6f}")
    print(f"Parámetros óptimos: {[round(p, 4) for p in opt_params]}")
