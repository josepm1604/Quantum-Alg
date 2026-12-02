#pragma once

#include <cmath>
#include <complex>
#include <cstddef>
#include <numbers>
#include <stdexcept>
#include <utility>
#include <vector>

namespace qsim {

using Complex = std::complex<double>;

enum class Pauli { I, X, Y, Z };

struct PauliTerm {
    double coeff;
    std::vector<std::pair<int, Pauli>> ops;
};

class StateVector {
public:
    explicit StateVector(int num_qubits)
        : num_qubits_(num_qubits), dim_(1ULL << num_qubits), state_(dim_, Complex{0.0, 0.0}) {
        if (num_qubits < 1) {
            throw std::invalid_argument("num_qubits debe ser >= 1");
        }
        state_[0] = Complex{1.0, 0.0};
    }

    int num_qubits() const noexcept { return num_qubits_; }
    std::size_t dim() const noexcept { return dim_; }
    const std::vector<Complex>& data() const noexcept { return state_; }

    void apply_single_qubit_gate(int qubit, Complex u00, Complex u01, Complex u10, Complex u11) {
        const std::size_t step = 1ULL << qubit;
        for (std::size_t base = 0; base < dim_; base += (step << 1)) {
            for (std::size_t offset = 0; offset < step; ++offset) {
                const std::size_t i0 = base + offset;
                const std::size_t i1 = i0 + step;
                const Complex a0 = state_[i0];
                const Complex a1 = state_[i1];
                state_[i0] = u00 * a0 + u01 * a1;
                state_[i1] = u10 * a0 + u11 * a1;
            }
        }
    }

    void x(int qubit) { apply_single_qubit_gate(qubit, 0.0, 1.0, 1.0, 0.0); }

    void y(int qubit) {
        apply_single_qubit_gate(qubit, 0.0, Complex{0.0, -1.0}, Complex{0.0, 1.0}, 0.0);
    }

    void z(int qubit) { apply_single_qubit_gate(qubit, 1.0, 0.0, 0.0, -1.0); }

    void h(int qubit) {
        const double inv_sqrt2 = 1.0 / std::sqrt(2.0);
        apply_single_qubit_gate(qubit, inv_sqrt2, inv_sqrt2, inv_sqrt2, -inv_sqrt2);
    }

    void rx(int qubit, double theta) {
        const double c = std::cos(theta / 2.0);
        const double s = std::sin(theta / 2.0);
        apply_single_qubit_gate(qubit, c, Complex{0.0, -s}, Complex{0.0, -s}, c);
    }

    void ry(int qubit, double theta) {
        const double c = std::cos(theta / 2.0);
        const double s = std::sin(theta / 2.0);
        apply_single_qubit_gate(qubit, c, -s, s, c);
    }

    void rz(int qubit, double theta) {
        const Complex e_neg = std::polar(1.0, -0.5 * theta);
        const Complex e_pos = std::polar(1.0, 0.5 * theta);
        apply_single_qubit_gate(qubit, e_neg, 0.0, 0.0, e_pos);
    }

    void cnot(int control, int target) {
        if (control == target) {
            throw std::invalid_argument("control y target deben ser distintos");
        }
        const std::size_t ctrl_mask = 1ULL << control;
        const std::size_t targ_mask = 1ULL << target;
        for (std::size_t idx = 0; idx < dim_; ++idx) {
            if ((idx & ctrl_mask) && !(idx & targ_mask)) {
                std::swap(state_[idx], state_[idx | targ_mask]);
            }
        }
    }

    void mcz(const std::vector<int>& qubits) {
        if (qubits.empty()) {
            throw std::invalid_argument("mcz requiere al menos un qubit");
        }
        std::size_t mask = 0;
        for (int q : qubits) {
            mask |= (1ULL << q);
        }
        for (std::size_t idx = 0; idx < dim_; ++idx) {
            if ((idx & mask) == mask) {
                state_[idx] = -state_[idx];
            }
        }
    }

    void rzz(int q1, int q2, double theta) {
        if (q1 == q2) {
            throw std::invalid_argument("q1 y q2 deben ser distintos");
        }
        const std::size_t m1 = 1ULL << q1;
        const std::size_t m2 = 1ULL << q2;
        const Complex phase_same = std::polar(1.0, -0.5 * theta);
        const Complex phase_diff = std::polar(1.0, 0.5 * theta);
        for (std::size_t idx = 0; idx < dim_; ++idx) {
            const bool b1 = (idx & m1) != 0;
            const bool b2 = (idx & m2) != 0;
            state_[idx] *= (b1 == b2) ? phase_same : phase_diff;
        }
    }

    std::vector<double> probabilities() const {
        std::vector<double> probs(dim_);
        for (std::size_t i = 0; i < dim_; ++i) {
            probs[i] = std::norm(state_[i]);
        }
        return probs;
    }

    double expectation_pauli_term(const std::vector<std::pair<int, Pauli>>& ops) const {
        if (ops.empty()) return 1.0;
        StateVector rotated = *this;
        std::size_t mask = 0;
        for (const auto& [q, p] : ops) {
            if (p == Pauli::I) continue;
            if (p == Pauli::X) rotated.h(q);
            else if (p == Pauli::Y) rotated.rx(q, std::numbers::pi / 2.0);
            mask |= (1ULL << q);
        }
        double exp_val = 0.0;
        for (std::size_t idx = 0; idx < dim_; ++idx) {
            const double prob = std::norm(rotated.state_[idx]);
            const int parity = __builtin_popcountll(idx & mask) & 1;
            exp_val += (parity == 0) ? prob : -prob;
        }
        return exp_val;
    }

    double expectation_hamiltonian(const std::vector<PauliTerm>& terms) const {
        double total = 0.0;
        for (const auto& t : terms) {
            total += t.coeff * expectation_pauli_term(t.ops);
        }
        return total;
    }

private:
    int num_qubits_;
    std::size_t dim_;
    std::vector<Complex> state_;
};

}  // namespace qsim
