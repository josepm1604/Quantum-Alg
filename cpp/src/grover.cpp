#include "qsim.hpp"

#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <numbers>
#include <numeric>
#include <string>
#include <utility>
#include <vector>

using qsim::StateVector;

void apply_phase_oracle(StateVector& sv, const std::string& target, const std::vector<int>& qubits) {
    for (std::size_t q = 0; q < target.size(); ++q) {
        if (target[q] == '0') {
            sv.x(static_cast<int>(q));
        }
    }
    sv.mcz(qubits);
    for (std::size_t q = 0; q < target.size(); ++q) {
        if (target[q] == '0') {
            sv.x(static_cast<int>(q));
        }
    }
}

void apply_diffuser(StateVector& sv, const std::vector<int>& qubits) {
    for (int q : qubits) {
        sv.h(q);
        sv.x(q);
    }
    sv.mcz(qubits);
    for (int q : qubits) {
        sv.x(q);
        sv.h(q);
    }
}

std::pair<std::string, double> run_grover(const std::string& target) {
    const int n = static_cast<int>(target.size());
    const int iterations = std::max(
        1, static_cast<int>(std::llround((std::numbers::pi / 4.0) * std::sqrt(static_cast<double>(1ULL << n)))));

    std::vector<int> qubits(n);
    std::iota(qubits.begin(), qubits.end(), 0);

    StateVector sv(n);
    for (int q : qubits) {
        sv.h(q);
    }

    for (int it = 0; it < iterations; ++it) {
        apply_phase_oracle(sv, target, qubits);
        apply_diffuser(sv, qubits);
    }

    const auto probs = sv.probabilities();
    const auto best_it = std::max_element(probs.begin(), probs.end());
    const std::size_t best_idx = static_cast<std::size_t>(std::distance(probs.begin(), best_it));

    std::string found(n, '0');
    for (int q = 0; q < n; ++q) {
        if ((best_idx >> q) & 1ULL) {
            found[q] = '1';
        }
    }
    return {found, *best_it};
}

int main() {
    const std::string target = "101";
    const auto [found, prob] = run_grover(target);
    std::cout << std::fixed << std::setprecision(6);
    std::cout << "Grover objetivo: " << target << " -> encontrado: " << found
              << " (prob=" << prob << ")\n";
    return 0;
}
