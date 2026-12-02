"""QML: Clasificador binario con Circuito Cuántico Parametrizado (PQC)."""

from __future__ import annotations

import math
from typing import List, Tuple

from qsim import StateVector


Sample = Tuple[Tuple[float, float], int]


def pqc_predict(x: Tuple[float, float], weights: List[float]) -> float:
    """Codifica x=(x0, x1) con rotaciones Ry y aplica 2 capas entrenables."""
    sv = StateVector(2)
    sv.ry(0, x[0])
    sv.ry(1, x[1])

    sv.ry(0, weights[0])
    sv.ry(1, weights[1])
    sv.cnot(0, 1)
    sv.ry(0, weights[2])
    sv.ry(1, weights[3])
    return sv.expectation_pauli_term({0: "Z"})


def mse_loss(dataset: List[Sample], weights: List[float]) -> float:
    total = 0.0
    for x, y in dataset:
        pred = pqc_predict(x, weights)
        diff = pred - y
        total += diff * diff
    return total / len(dataset)


def train_qml(epochs: int = 60, lr: float = 0.25) -> Tuple[List[float], float, float]:
    # Dataset linealmente separable en espacio de ángulos (etiquetas +1 / -1)
    dataset: List[Sample] = [
        ((0.2, 0.2), 1),
        ((0.3, 0.1), 1),
        ((0.1, 0.4), 1),
        ((2.8, 2.7), -1),
        ((2.9, 3.0), -1),
        ((2.6, 2.9), -1),
    ]
    weights = [0.5, -0.4, 0.3, -0.2]
    shift = math.pi / 2.0

    for _ in range(epochs):
        grad = [0.0] * len(weights)
        for x, y in dataset:
            pred = pqc_predict(x, weights)
            err = 2.0 * (pred - y) / len(dataset)
            for i in range(len(weights)):
                w_plus = weights.copy()
                w_minus = weights.copy()
                w_plus[i] += shift
                w_minus[i] -= shift
                d_pred = 0.5 * (pqc_predict(x, w_plus) - pqc_predict(x, w_minus))
                grad[i] += err * d_pred
        weights = [w - lr * g for w, g in zip(weights, grad)]

    correct = sum(
        1 for x, y in dataset if (1 if pqc_predict(x, weights) >= 0 else -1) == y
    )
    accuracy = correct / len(dataset)
    return weights, mse_loss(dataset, weights), accuracy


if __name__ == "__main__":
    w, loss, acc = train_qml()
    print(f"QML Loss final: {loss:.6f} | Accuracy: {acc * 100:.1f}%")
    print(f"Pesos entrenados: {[round(v, 4) for v in w]}")
