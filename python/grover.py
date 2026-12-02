"""Algoritmo de búsqueda de Grover en Python puro."""

from __future__ import annotations

import math
from typing import Optional, Tuple

from qsim import StateVector


def apply_phase_oracle(sv: StateVector, target: str) -> None:
    """Invierte la fase del estado base |target>."""
    qubits = list(range(len(target)))
    for q, bit in enumerate(target):
        if bit == "0":
            sv.x(q)
    sv.mcz(qubits)
    for q, bit in enumerate(target):
        if bit == "0":
            sv.x(q)


def apply_diffuser(sv: StateVector, num_qubits: int) -> None:
    """Operador de difusión de Grover: 2|s><s| - I."""
    qubits = list(range(num_qubits))
    for q in qubits:
        sv.h(q)
        sv.x(q)
    sv.mcz(qubits)
    for q in qubits:
        sv.x(q)
        sv.h(q)


def run_grover(target: str = "101", iterations: Optional[int] = None) -> Tuple[str, float]:
    """Busca un estado marcado en una base de tamaño N = 2^n en O(sqrt(N)) consultas."""
    if not target or any(c not in "01" for c in target):
        raise ValueError("target debe ser una cadena binaria no vacía")

    n = len(target)
    if iterations is None:
        iterations = max(1, round((math.pi / 4.0) * math.sqrt(1 << n)))

    sv = StateVector(n)
    for q in range(n):
        sv.h(q)

    for _ in range(iterations):
        apply_phase_oracle(sv, target)
        apply_diffuser(sv, n)

    return sv.most_probable_bitstring()


if __name__ == "__main__":
    target = "101"
    found, prob = run_grover(target)
    print(f"Grover objetivo: {target} -> encontrado: {found} (prob={prob:.6f})")
