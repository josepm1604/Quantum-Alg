#include "qsim.hpp"

#include <cmath>
#include <cstdlib>
#include <iostream>
#include <numeric>

namespace {
void require(bool cond, const char* msg) {
    if (!cond) {
        std::cerr << "FAIL: " << msg << '\n';
        std::exit(1);
    }
}
}  // namespace

int main() {
    // 1. Verificar estado de Bell
    qsim::StateVector sv(2);
    sv.h(0);
    sv.cnot(0, 1);
    const auto probs = sv.probabilities();
    const double total_prob = std::accumulate(probs.begin(), probs.end(), 0.0);
    require(std::abs(total_prob - 1.0) < 1e-9, "Probabilidades deben sumar 1");
    require(std::abs(probs[0] - 0.5) < 1e-9, "P(|00>) debe ser 0.5");
    require(std::abs(probs[3] - 0.5) < 1e-9, "P(|11>) debe ser 0.5");

    // 2. Verificar valor esperado de Z_0 Z_1 en |Phi+> debe ser +1
    const double zz = sv.expectation_pauli_term({{0, qsim::Pauli::Z}, {1, qsim::Pauli::Z}});
    require(std::abs(zz - 1.0) < 1e-9, "<Z0 Z1> en |Phi+> debe ser +1");

    // 3. Verificar valor esperado de X_0 X_1 en |Phi+> debe ser +1
    const double xx = sv.expectation_pauli_term({{0, qsim::Pauli::X}, {1, qsim::Pauli::X}});
    require(std::abs(xx - 1.0) < 1e-9, "<X0 X1> en |Phi+> debe ser +1");

    std::cout << "Todos los tests de qsim.hpp pasaron correctamente.\n";
    return 0;
}
