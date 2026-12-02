# 05. Algoritmo de Deutsch-Jozsa

## Idea central
Dada una función booleana $f: \{0,1\}^n \to \{0,1\}$ con la promesa de que es **constante** (siempre 0 o siempre 1) o **balanceada** (devuelve 0 en la mitad de las entradas y 1 en la otra mitad), el algoritmo la clasifica con **una sola consulta** al oráculo cuántico $U_f$.

## Flujo del circuito
1. Inicializar $n$ qubits de entrada en $|0\rangle^{\otimes n}$ y 1 ancilla en $|1\rangle$.
2. Aplicar Hadamard $H$ a todos los qubits: el registro de entrada queda en $|+\rangle^{\otimes n}$ y la ancilla en $|-\rangle$.
3. Aplicar el oráculo $U_f |x\rangle|y\rangle = |x\rangle|y \oplus f(x)\rangle$, que introduce el *phase kickback* $(-1)^{f(x)}|x\rangle$.
4. Aplicar $H^{\otimes n}$ al registro de entrada y medir.
5. Si $P(0\dots0) = 1$, $f$ es **constante**; si $P(0\dots0) = 0$, $f$ es **balanceada**.

## Ventaja cuántica
Clásicamente, en el peor caso se requieren $2^{n-1} + 1$ consultas deterministas; cuánticamente basta **1 consulta**.
