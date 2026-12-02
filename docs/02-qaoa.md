# 02. QAOA (Quantum Approximate Optimization Algorithm)

## Idea central
Resolver problemas de optimización combinatoria (NP-duros) discretizando una evolución adiabática en $p$ capas de compuertas.

## Formulación (Max-Cut)
Dado un grafo $G=(V,E)$, buscamos dividir los nodos en dos conjuntos ($s_i \in \{-1, +1\}$) maximizando las aristas cortadas:

$$C(s) = \frac{1}{2} \sum_{(i,j) \in E} (1 - s_i s_j)$$

En términos de operadores de Pauli, $s_i \to Z_i$, por lo que el Hamiltoniano de costo es:

$$H_C = \frac{1}{2} \sum_{(i,j) \in E} (I - Z_i Z_j)$$

## Circuito QAOA
1. Estado inicial en superposición uniforme: $|+\rangle^{\otimes n} = H^{\otimes n}|0\rangle^{\otimes n}$.
2. Alternar $p$ capas con parámetros $(\gamma_k, \beta_k)$:
   * **Separador de fase (Costo):** $U_C(\gamma) = e^{-i \gamma H_C}$ (implementado con compuertas $R_{ZZ}$).
   * **Mezclador (Mixer):** $U_M(\beta) = e^{-i \beta \sum_i X_i} = \prod_i R_X(2\beta)$.
3. Medir en base $Z$ y optimizar $(\vec{\gamma}, \vec{\beta})$ clásicamente para maximizar $\langle H_C \rangle$.

## Preguntas frecuentes de entrevista
* **¿Qué pasa cuando $p \to \infty$?**
  QAOA converge a la solución exacta por el teorema adiabático (trotterización de la evolución continua).
* **¿Por qué elegir $H_M = \sum X_i$?**
  Porque $|+\rangle^{\otimes n}$ es el estado de mayor/menor energía de $H_M$ y $X_i$ permite transiciones entre bitstrings con bit-flips (exploración del espacio de soluciones).
