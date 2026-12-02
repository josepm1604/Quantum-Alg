# 06. Algoritmo de Bernstein-Vazirani

## Idea central
Encuentra una cadena binaria oculta $s \in \{0,1\}^n$ evaluando un oráculo para $f(x) = s \cdot x \pmod 2$ en **una sola consulta** cuántica (frente a $n$ consultas clásicas).

## Flujo del circuito
1. Preparar $|0\rangle^{\otimes n}|1\rangle$ y aplicar $H^{\otimes (n+1)}$ para obtener $|+\rangle^{\otimes n}|-\rangle$.
2. Aplicar el oráculo $U_f$: una compuerta `CNOT(q, ancilla)` por cada bit $s_q = 1$.
3. Por *phase kickback*, el estado de entrada se transforma en:
   $$\frac{1}{\sqrt{2^n}} \sum_{x \in \{0,1\}^n} (-1)^{s \cdot x} |x\rangle$$
4. Aplicar $H^{\otimes n}$ al registro de entrada produce $|s\rangle$ con probabilidad $1$.
