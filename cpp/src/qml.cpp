#include "qsim.hpp"

#include <iomanip>
#include <iostream>
#include <numbers>
#include <vector>

struct Sample {
    double x0;
    double x1;
    int label;
};

double pqc_predict(double x0, double x1, const std::vector<double>& w) {
    qsim::StateVector sv(2);
    sv.ry(0, x0);
    sv.ry(1, x1);
    sv.ry(0, w[0]);
    sv.ry(1, w[1]);
    sv.cnot(0, 1);
    sv.ry(0, w[2]);
    sv.ry(1, w[3]);
    return sv.expectation_pauli_term({{0, qsim::Pauli::Z}});
}

int main() {
    const std::vector<Sample> dataset = {
        {0.2, 0.2, 1},  {0.3, 0.1, 1},  {0.1, 0.4, 1},
        {2.8, 2.7, -1}, {2.9, 3.0, -1}, {2.6, 2.9, -1},
    };
    std::vector<double> weights = {0.5, -0.4, 0.3, -0.2};
    constexpr double lr = 0.25;
    constexpr double shift = std::numbers::pi / 2.0;

    for (int epoch = 0; epoch < 60; ++epoch) {
        std::vector<double> grad(weights.size(), 0.0);
        for (const auto& s : dataset) {
            const double pred = pqc_predict(s.x0, s.x1, weights);
            const double err = 2.0 * (pred - s.label) / static_cast<double>(dataset.size());
            for (std::size_t i = 0; i < weights.size(); ++i) {
                auto w_plus = weights;
                auto w_minus = weights;
                w_plus[i] += shift;
                w_minus[i] -= shift;
                const double d_pred =
                    0.5 * (pqc_predict(s.x0, s.x1, w_plus) - pqc_predict(s.x0, s.x1, w_minus));
                grad[i] += err * d_pred;
            }
        }
        for (std::size_t i = 0; i < weights.size(); ++i) {
            weights[i] -= lr * grad[i];
        }
    }

    int correct = 0;
    double loss = 0.0;
    for (const auto& s : dataset) {
        const double pred = pqc_predict(s.x0, s.x1, weights);
        loss += (pred - s.label) * (pred - s.label);
        if ((pred >= 0.0 ? 1 : -1) == s.label) ++correct;
    }
    loss /= static_cast<double>(dataset.size());

    std::cout << std::fixed << std::setprecision(4);
    std::cout << "QML Loss final: " << loss << " | Accuracy: "
              << (100.0 * correct / static_cast<double>(dataset.size())) << "%\n";
    return 0;
}
