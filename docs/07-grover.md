# 07. Algoritmo de Búsqueda de Grover

## Idea central
Encuentra un elemento marcado $w$ en un espacio no estructurado de tamaño $N = 2^n$ en $O(\sqrt{N})$ consultas al oráculo, logrando una **aceleración cuadrática** respecto a la búsqueda clásica $O(N)$.

## Componentes
1. **Superposición inicial:** $H^{\otimes n}|0\rangle^{\otimes n} = |s\rangle$.
2. **Oráculo de fase ($U_w$):** Invierte el signo únicamente del estado objetivo $|w\rangle$: $U_w = I - 2|w\rangle\langle w|$.
3. **Operador de difusión ($U_s$):** Refleja respecto a $|s\rangle$:
   $$U_s = 2|s\rangle\langle s| - I = H^{\otimes n} X^{\otimes n} (\text{MCZ}) X^{\otimes n} H^{\otimes n}$$
4. **Iteraciones óptimas:** $\approx \left\lfloor \frac{\pi}{4}\sqrt{N} \right\rceil$ aplicaciones de $U_s U_w$ amplifican la amplitud de $|w\rangle$ cerca de $1$.
