"""Algoritmo de Deutsch-Jozsa en Python puro."""

from __future__ import annotations

from typing import Tuple

from qsim import StateVector


def run_deutsch_jozsa(num_qubits: int = 3, oracle_type: str = "balanced") -> Tuple[str, float]:
    """Determina con una sola consulta si f:{0,1}^n -> {0,1} es constante o balanceada."""
    if num_qubits < 1:
        raise ValueError("num_qubits debe ser >= 1")
    if oracle_type not in {"constant_0", "constant_1", "balanced"}:
        raise ValueError(f"Tipo de oráculo inválido: {oracle_type}")

    sv = StateVector(num_qubits + 1)
    ancilla = num_qubits

    # Preparar ancilla en |-> = H X |0> y registro de entrada en |+>^n
    sv.x(ancilla)
    for q in range(num_qubits + 1):
        sv.h(q)

    # Oráculo U_f
    if oracle_type == "constant_1":
        sv.x(ancilla)
    elif oracle_type == "balanced":
        for q in range(num_qubits):
            sv.cnot(q, ancilla)

    # Interferencia en el registro de entrada
    for q in range(num_qubits):
        sv.h(q)

    input_mask = (1 << num_qubits) - 1
    probs = sv.probabilities()
    p_all_zero = sum(p for idx, p in enumerate(probs) if (idx & input_mask) == 0)
    classification = "constant" if p_all_zero > 0.5 else "balanced"
    return classification, p_all_zero


if __name__ == "__main__":
    for kind in ("constant_0", "constant_1", "balanced"):
        result, p_zero = run_deutsch_jozsa(num_qubits=3, oracle_type=kind)
        print(f"Deutsch-Jozsa ({kind}): {result} (P(0...0) = {p_zero:.6f})")
