#include <algorithm>
#include <cmath>
#include <iostream>
#include <random>
#include <utility>
#include <vector>

using Edge = std::pair<int, int>;

int cut_value(const std::vector<int>& spins, const std::vector<Edge>& edges) {
    int cut = 0;
    for (const auto& [u, v] : edges) {
        if (spins[u] != spins[v]) ++cut;
    }
    return cut;
}

int main() {
    constexpr int num_nodes = 4;
    constexpr int trotter_slices = 8;
    constexpr int sweeps = 250;
    const std::vector<Edge> edges = {{0, 1}, {1, 2}, {2, 3}, {3, 0}};

    std::vector<std::vector<int>> adj(num_nodes);
    for (const auto& [u, v] : edges) {
        adj[u].push_back(v);
        adj[v].push_back(u);
    }

    std::mt19937 rng(42);
    std::uniform_int_distribution<int> bit_dist(0, 1);
    std::uniform_real_distribution<double> uni(0.0, 1.0);

    std::vector<std::vector<int>> slices(trotter_slices, std::vector<int>(num_nodes));
    for (auto& sl : slices) {
        for (int& s : sl) s = bit_dist(rng) ? 1 : -1;
    }

    constexpr double temp = 0.25;
    constexpr double beta = 1.0 / temp;

    for (int step = 0; step < sweeps; ++step) {
        const double progress = static_cast<double>(step) / (sweeps - 1);
        const double gamma = 2.5 * (1.0 - progress) + 1e-4;
        const double j_perp = -0.5 * temp * std::log(std::tanh(beta * gamma / trotter_slices));

        for (int m = 0; m < trotter_slices; ++m) {
            const int m_prev = (m - 1 + trotter_slices) % trotter_slices;
            const int m_next = (m + 1) % trotter_slices;
            for (int i = 0; i < num_nodes; ++i) {
                const int s = slices[m][i];
                double nbr_sum = 0.0;
                for (int nbr : adj[i]) nbr_sum += slices[m][nbr];
                const double delta_classical = -2.0 * s * nbr_sum / trotter_slices;
                const double delta_quantum =
                    2.0 * j_perp * s * (slices[m_prev][i] + slices[m_next][i]);
                const double delta_e = delta_classical + delta_quantum;
                if (delta_e <= 0.0 || uni(rng) < std::exp(-beta * delta_e)) {
                    slices[m][i] = -s;
                }
            }
        }
    }

    int best_cut = 0;
    for (const auto& sl : slices) {
        best_cut = std::max(best_cut, cut_value(sl, edges));
    }

    std::cout << "Quantum Annealing mejor corte: " << best_cut << " (optimo = 4)\n";
    return 0;
}
