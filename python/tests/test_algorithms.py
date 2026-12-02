import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from annealing import simulated_quantum_annealing
from bernstein_vazirani import run_bernstein_vazirani
from deutsch_jozsa import run_deutsch_jozsa
from grover import run_grover
from qaoa import run_qaoa_maxcut
from qml import train_qml
from qsim import StateVector
from vqe import run_vqe


class TestQuantumHybridAlgorithms(unittest.TestCase):
    def test_bell_state_normalization(self) -> None:
        sv = StateVector(2)
        sv.h(0)
        sv.cnot(0, 1)
        probs = sv.probabilities()
        self.assertAlmostEqual(sum(probs), 1.0, places=9)
        self.assertAlmostEqual(probs[0], 0.5, places=9)
        self.assertAlmostEqual(probs[3], 0.5, places=9)

    def test_vqe_converges_near_ground_state(self) -> None:
        _, energy = run_vqe(steps=80, lr=0.25)
        self.assertLess(energy, -1.80)

    def test_qaoa_maxcut_cycle4(self) -> None:
        _, _, exp_cut, _, prob = run_qaoa_maxcut(p=2, steps=120, lr=0.04)
        self.assertGreater(exp_cut, 3.9)
        self.assertGreater(prob, 0.45)

    def test_qml_classifier_accuracy(self) -> None:
        _, loss, acc = train_qml(epochs=60, lr=0.25)
        self.assertEqual(acc, 1.0)
        self.assertLess(loss, 0.15)

    def test_quantum_annealing_maxcut(self) -> None:
        _, best_cut = simulated_quantum_annealing()
        self.assertEqual(best_cut, 4)

    def test_deutsch_jozsa_constant_and_balanced(self) -> None:
        res_c0, p_c0 = run_deutsch_jozsa(num_qubits=3, oracle_type="constant_0")
        res_c1, p_c1 = run_deutsch_jozsa(num_qubits=3, oracle_type="constant_1")
        res_b, p_b = run_deutsch_jozsa(num_qubits=3, oracle_type="balanced")
        self.assertEqual(res_c0, "constant")
        self.assertAlmostEqual(p_c0, 1.0, places=9)
        self.assertEqual(res_c1, "constant")
        self.assertAlmostEqual(p_c1, 1.0, places=9)
        self.assertEqual(res_b, "balanced")
        self.assertAlmostEqual(p_b, 0.0, places=9)

    def test_bernstein_vazirani_recovers_secret(self) -> None:
        secret = "10110"
        recovered, prob = run_bernstein_vazirani(secret)
        self.assertEqual(recovered, secret)
        self.assertAlmostEqual(prob, 1.0, places=9)

    def test_grover_finds_target(self) -> None:
        target = "101"
        found, prob = run_grover(target)
        self.assertEqual(found, target)
        self.assertGreater(prob, 0.94)


if __name__ == "__main__":
    unittest.main()
