#include "qsim.hpp"

#include <iomanip>
#include <iostream>
#include <string>
#include <utility>

using qsim::StateVector;

std::pair<std::string, double> run_deutsch_jozsa(int num_qubits, const std::string& oracle_type) {
    StateVector sv(num_qubits + 1);
    const int ancilla = num_qubits;

    sv.x(ancilla);
    for (int q = 0; q <= num_qubits; ++q) {
        sv.h(q);
    }

    if (oracle_type == "constant_1") {
        sv.x(ancilla);
    } else if (oracle_type == "balanced") {
        for (int q = 0; q < num_qubits; ++q) {
            sv.cnot(q, ancilla);
        }
    }

    for (int q = 0; q < num_qubits; ++q) {
        sv.h(q);
    }

    const std::size_t input_mask = (1ULL << num_qubits) - 1;
    const auto probs = sv.probabilities();
    double p_all_zero = 0.0;
    for (std::size_t idx = 0; idx < probs.size(); ++idx) {
        if ((idx & input_mask) == 0) {
            p_all_zero += probs[idx];
        }
    }
    const std::string classification = (p_all_zero > 0.5) ? "constant" : "balanced";
    return {classification, p_all_zero};
}

int main() {
    std::cout << std::fixed << std::setprecision(6);
    for (const char* kind : {"constant_0", "constant_1", "balanced"}) {
        const auto [result, p_zero] = run_deutsch_jozsa(3, kind);
        std::cout << "Deutsch-Jozsa (" << kind << "): " << result
                  << " (P(0...0) = " << p_zero << ")\n";
    }
    return 0;
}
