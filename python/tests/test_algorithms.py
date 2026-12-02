import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from annealing import simulated_quantum_annealing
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


if __name__ == "__main__":
    unittest.main()
