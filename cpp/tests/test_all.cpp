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

    // 4. Verificar compuerta mcz sobre |11>
    qsim::StateVector sv_mcz(2);
    sv_mcz.x(0);
    sv_mcz.x(1);
    sv_mcz.mcz({0, 1});
    require(std::abs(sv_mcz.data()[3].real() + 1.0) < 1e-9, "mcz debe invertir fase de |11>");

    // 5. Verificar algoritmo de Grover en 2 qubits (1 iteracion da probabilidad 1.0)
    qsim::StateVector sv_grover(2);
    sv_grover.h(0);
    sv_grover.h(1);
    sv_grover.mcz({0, 1});  // Oraculo para |11>
    sv_grover.h(0);
    sv_grover.h(1);
    sv_grover.x(0);
    sv_grover.x(1);
    sv_grover.mcz({0, 1});
    sv_grover.x(0);
    sv_grover.x(1);
    sv_grover.h(0);
    sv_grover.h(1);
    require(std::abs(sv_grover.probabilities()[3] - 1.0) < 1e-9,
            "Grover en 2 qubits debe encontrar |11> con probabilidad 1.0");

    std::cout << "Todos los tests de qsim.hpp pasaron correctamente.\n";
    return 0;
}
