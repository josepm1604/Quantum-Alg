#include "qsim.hpp"

#include <iomanip>
#include <iostream>
#include <utility>
#include <vector>

using Edge = std::pair<int, int>;

double qaoa_expected_cut(int num_qubits, const std::vector<Edge>& edges,
                         const std::vector<double>& params, int p) {
    qsim::StateVector sv(num_qubits);
    for (int q = 0; q < num_qubits; ++q) sv.h(q);

    for (int layer = 0; layer < p; ++layer) {
        const double gamma = params[layer];
        const double beta = params[p + layer];
        for (const auto& [u, v] : edges) {
            sv.rzz(u, v, -gamma);
        }
        for (int q = 0; q < num_qubits; ++q) {
            sv.rx(q, 2.0 * beta);
        }
    }

    std::vector<qsim::PauliTerm> hc;
    for (const auto& [u, v] : edges) {
        hc.push_back({0.5, {}});
        hc.push_back({-0.5, {{u, qsim::Pauli::Z}, {v, qsim::Pauli::Z}}});
    }
    return sv.expectation_hamiltonian(hc);
}

int main() {
    constexpr int num_qubits = 4;
    constexpr int p = 2;
    const std::vector<Edge> edges = {{0, 1}, {1, 2}, {2, 3}, {3, 0}};
    std::vector<double> params = {0.2, 0.7, 0.7, 0.3};

    constexpr double lr = 0.04;
    constexpr double eps = 1e-3;
    for (int step = 0; step < 120; ++step) {
        const double base = qaoa_expected_cut(num_qubits, edges, params, p);
        std::vector<double> grad(params.size(), 0.0);
        for (std::size_t i = 0; i < params.size(); ++i) {
            auto trial = params;
            trial[i] += eps;
            grad[i] = (qaoa_expected_cut(num_qubits, edges, trial, p) - base) / eps;
        }
        for (std::size_t i = 0; i < params.size(); ++i) {
            params[i] += lr * grad[i];
        }
    }

    std::cout << std::fixed << std::setprecision(4);
    std::cout << "QAOA Max-Cut esperado: " << qaoa_expected_cut(num_qubits, edges, params, p)
              << " (optimo = 4.0)\n";
    return 0;
}
