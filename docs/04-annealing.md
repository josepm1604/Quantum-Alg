# 04. Quantum Annealing (Recocido Cuántico)

## Idea central
Paradigma analógico/adiabático para resolver problemas de optimización **QUBO** o **Ising** sin usar compuertas lógicas universales.

## Hamiltoniano dependiente del tiempo
El sistema evoluciona lentamente desde $t=0$ hasta $t=T$:

$$H(t) = A(t) H_{\text{inicial}} + B(t) H_{\text{problema}}$$

* Al inicio ($t=0$): $A(0) \gg B(0)$, domina $H_{\text{inicial}} = -\sum_i X_i$ (campo transversal que crea superposición).
* Al final ($t=T$): $B(T) \gg A(T)$, domina $H_{\text{problema}} = \sum_i h_i Z_i + \sum_{i<j} J_{ij} Z_i Z_j$.

## Diferencia con Simulated Annealing (clásico)
* **Simulated Annealing:** Usa fluctuaciones térmicas ($T \to 0$) para saltar barreras de energía; puede quedar atrapado en mínimos locales estrechos pero altos.
* **Quantum Annealing:** Usa fluctuaciones cuánticas ($\Gamma \to 0$, campo transversal) para **atravesar por efecto túnel** barreras altas y estrechas.

## Simulación clásica (SQA / Path-Integral Monte Carlo)
Mediante la transformación de **Suzuki-Trotter**, un sistema cuántico de $n$ espines en $D$ dimensiones se mapea a $M$ copias clásicas (*Trotter slices*) acopladas en una dimensión extra de tiempo imaginario, lo que permite simular *Quantum Annealing* en CPU clásica.
