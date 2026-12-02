"""Algoritmo de Bernstein-Vazirani en Python puro."""

from __future__ import annotations

from typing import Tuple

from qsim import StateVector


def run_bernstein_vazirani(secret: str = "1011") -> Tuple[str, float]:
    """Recupera la cadena secreta s en f(x) = s·x (mod 2) con una sola consulta."""
    if not secret or any(c not in "01" for c in secret):
        raise ValueError("secret debe ser una cadena binaria no vacía")

    n = len(secret)
    sv = StateVector(n + 1)
    ancilla = n

    sv.x(ancilla)
    for q in range(n + 1):
        sv.h(q)

    # Oráculo U_f: aplica CNOT(q, ancilla) cuando s_q == '1'
    for q, bit in enumerate(secret):
        if bit == "1":
            sv.cnot(q, ancilla)

    for q in range(n):
        sv.h(q)

    probs = sv.probabilities()
    input_mask = (1 << n) - 1
    marginal = [0.0] * (1 << n)
    for idx, p in enumerate(probs):
        marginal[idx & input_mask] += p

    best_idx = max(range(1 << n), key=lambda i: marginal[i])
    recovered = format(best_idx, f"0{n}b")[::-1]
    return recovered, marginal[best_idx]


if __name__ == "__main__":
    secret = "1011"
    recovered, prob = run_bernstein_vazirani(secret)
    print(f"Bernstein-Vazirani secreto: {secret} -> recuperado: {recovered} (prob={prob:.6f})")
