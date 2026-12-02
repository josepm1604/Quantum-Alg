"""Simulador ligero de statevector sin dependencias externas (qubit 0 = LSB)."""

from __future__ import annotations

import cmath
import math
from typing import Dict, Iterable, List, Tuple


Matrix2x2 = Tuple[Tuple[complex, complex], Tuple[complex, complex]]


class StateVector:
    """Representa un estado cuántico puro de N qubits en la base computacional."""

    def __init__(self, num_qubits: int) -> None:
        if num_qubits < 1:
            raise ValueError("num_qubits debe ser >= 1")
        self.num_qubits = num_qubits
        self.dim = 1 << num_qubits
        self.state: List[complex] = [0j] * self.dim
        self.state[0] = 1.0 + 0j

    def copy(self) -> "StateVector":
        clone = StateVector(self.num_qubits)
        clone.state = self.state.copy()
        return clone

    def apply_single_qubit_gate(self, qubit: int, gate: Matrix2x2) -> None:
        """Aplica una compuerta unitaria 2x2 al qubit indicado."""
        step = 1 << qubit
        u00, u01 = gate[0]
        u10, u11 = gate[1]
        for base in range(0, self.dim, step << 1):
            for offset in range(step):
                i0 = base + offset
                i1 = i0 + step
                a0, a1 = self.state[i0], self.state[i1]
                self.state[i0] = u00 * a0 + u01 * a1
                self.state[i1] = u10 * a0 + u11 * a1

    def x(self, qubit: int) -> None:
        self.apply_single_qubit_gate(qubit, ((0j, 1 + 0j), (1 + 0j, 0j)))

    def y(self, qubit: int) -> None:
        self.apply_single_qubit_gate(qubit, ((0j, -1j), (1j, 0j)))

    def z(self, qubit: int) -> None:
        self.apply_single_qubit_gate(qubit, ((1 + 0j, 0j), (0j, -1 + 0j)))

    def h(self, qubit: int) -> None:
        inv_sqrt2 = 1.0 / math.sqrt(2.0)
        self.apply_single_qubit_gate(
            qubit,
            ((inv_sqrt2 + 0j, inv_sqrt2 + 0j), (inv_sqrt2 + 0j, -inv_sqrt2 + 0j)),
        )

    def rx(self, qubit: int, theta: float) -> None:
        c = math.cos(theta / 2.0)
        s = math.sin(theta / 2.0)
        self.apply_single_qubit_gate(qubit, ((c + 0j, -1j * s), (-1j * s, c + 0j)))

    def ry(self, qubit: int, theta: float) -> None:
        c = math.cos(theta / 2.0)
        s = math.sin(theta / 2.0)
        self.apply_single_qubit_gate(qubit, ((c + 0j, -s + 0j), (s + 0j, c + 0j)))

    def rz(self, qubit: int, theta: float) -> None:
        e_neg = cmath.exp(-0.5j * theta)
        e_pos = cmath.exp(0.5j * theta)
        self.apply_single_qubit_gate(qubit, ((e_neg, 0j), (0j, e_pos)))

    def cnot(self, control: int, target: int) -> None:
        if control == target:
            raise ValueError("control y target deben ser distintos")
        ctrl_mask = 1 << control
        targ_mask = 1 << target
        for idx in range(self.dim):
            if (idx & ctrl_mask) and not (idx & targ_mask):
                partner = idx | targ_mask
                self.state[idx], self.state[partner] = self.state[partner], self.state[idx]

    def mcz(self, qubits: Iterable[int]) -> None:
        """Aplica Z multicontrolada: invierte la fase cuando todos los qubits dados están en |1>."""
        mask = 0
        for q in qubits:
            mask |= 1 << q
        if mask == 0:
            raise ValueError("mcz requiere al menos un qubit")
        for idx in range(self.dim):
            if (idx & mask) == mask:
                self.state[idx] = -self.state[idx]

    def rzz(self, q1: int, q2: int, theta: float) -> None:
        """Aplica exp(-i * (theta / 2) * Z_q1 Z_q2)."""
        if q1 == q2:
            raise ValueError("q1 y q2 deben ser distintos")
        m1 = 1 << q1
        m2 = 1 << q2
        phase_same = cmath.exp(-0.5j * theta)
        phase_diff = cmath.exp(0.5j * theta)
        for idx in range(self.dim):
            b1 = 1 if (idx & m1) else 0
            b2 = 1 if (idx & m2) else 0
            self.state[idx] *= phase_same if b1 == b2 else phase_diff

    def probabilities(self) -> List[float]:
        return [abs(amp) ** 2 for amp in self.state]

    def expectation_pauli_term(self, ops: Dict[int, str]) -> float:
        """Calcula <psi | P | psi> donde ops mapea {qubit: 'X'|'Y'|'Z'}."""
        if not ops:
            return 1.0
        rotated = self.copy()
        for q, pauli in ops.items():
            if pauli == "X":
                rotated.h(q)
            elif pauli == "Y":
                rotated.rx(q, math.pi / 2.0)
            elif pauli != "Z":
                raise ValueError(f"Operador Pauli inválido: {pauli}")

        probs = rotated.probabilities()
        mask = 0
        for q in ops:
            mask |= 1 << q

        exp_val = 0.0
        for idx, prob in enumerate(probs):
            parity = (idx & mask).bit_count() & 1
            exp_val += prob if parity == 0 else -prob
        return exp_val

    def expectation_hamiltonian(self, terms: Iterable[Tuple[float, Dict[int, str]]]) -> float:
        """Calcula <psi | H | psi> para H = sum(coeff * PauliTerm)."""
        return sum(coeff * self.expectation_pauli_term(ops) for coeff, ops in terms)

    def most_probable_bitstring(self) -> Tuple[str, float]:
        probs = self.probabilities()
        best_idx = max(range(self.dim), key=lambda i: probs[i])
        bitstring = format(best_idx, f"0{self.num_qubits}b")[::-1]
        return bitstring, probs[best_idx]
