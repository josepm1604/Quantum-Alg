#include "qsim.hpp"

#include <algorithm>
#include <iomanip>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

using qsim::StateVector;

std::pair<std::string, double> run_bernstein_vazirani(const std::string& secret) {
    const int n = static_cast<int>(secret.size());
    StateVector sv(n + 1);
    const int ancilla = n;

    sv.x(ancilla);
    for (int q = 0; q <= n; ++q) {
        sv.h(q);
    }

    for (int q = 0; q < n; ++q) {
        if (secret[q] == '1') {
            sv.cnot(q, ancilla);
        }
    }

    for (int q = 0; q < n; ++q) {
        sv.h(q);
    }

    const std::size_t input_dim = 1ULL << n;
    const std::size_t input_mask = input_dim - 1;
    const auto probs = sv.probabilities();
    std::vector<double> marginal(input_dim, 0.0);
    for (std::size_t idx = 0; idx < probs.size(); ++idx) {
        marginal[idx & input_mask] += probs[idx];
    }

    const auto best_it = std::max_element(marginal.begin(), marginal.end());
    const std::size_t best_idx = static_cast<std::size_t>(std::distance(marginal.begin(), best_it));

    std::string recovered(n, '0');
    for (int q = 0; q < n; ++q) {
        if ((best_idx >> q) & 1ULL) {
            recovered[q] = '1';
        }
    }
    return {recovered, *best_it};
}

int main() {
    const std::string secret = "1011";
    const auto [recovered, prob] = run_bernstein_vazirani(secret);
    std::cout << std::fixed << std::setprecision(6);
    std::cout << "Bernstein-Vazirani secreto: " << secret << " -> recuperado: " << recovered
              << " (prob=" << prob << ")\n";
    return 0;
}
