#include "qsim.hpp"

#include <iomanip>
#include <iostream>
#include <numbers>
#include <vector>

using qsim::Pauli;
using qsim::PauliTerm;
using qsim::StateVector;

double vqe_energy(const std::vector<double>& params) {
    static const std::vector<PauliTerm> h2_hamiltonian = {
        {-1.0523732, {}},
        {0.3979374, {{0, Pauli::Z}}},
        {-0.3979374, {{1, Pauli::Z}}},
        {-0.0112801, {{0, Pauli::Z}, {1, Pauli::Z}}},
        {0.1809312, {{0, Pauli::X}, {1, Pauli::X}}},
    };

    StateVector sv(2);
    sv.ry(0, params[0]);
    sv.ry(1, params[1]);
    sv.cnot(0, 1);
    sv.ry(0, params[2]);
    sv.ry(1, params[3]);
    return sv.expectation_hamiltonian(h2_hamiltonian);
}

int main() {
    std::vector<double> params = {0.2, 0.3, -0.2, 0.4};
    constexpr double lr = 0.25;
    constexpr double shift = std::numbers::pi / 2.0;

    for (int step = 0; step < 80; ++step) {
        std::vector<double> grad(params.size(), 0.0);
        for (std::size_t i = 0; i < params.size(); ++i) {
            auto p_plus = params;
            auto p_minus = params;
            p_plus[i] += shift;
            p_minus[i] -= shift;
            grad[i] = 0.5 * (vqe_energy(p_plus) - vqe_energy(p_minus));
        }
        for (std::size_t i = 0; i < params.size(); ++i) {
            params[i] -= lr * grad[i];
        }
    }

    std::cout << std::fixed << std::setprecision(6);
    std::cout << "VQE Energia minima encontrada: " << vqe_energy(params) << '\n';
    return 0;
}
