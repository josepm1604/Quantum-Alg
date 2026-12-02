# 01. VQE (Variational Quantum Eigensolver)

## Idea central
Encontrar el autovalor mínimo (energía del estado base $E_0$) de un Hamiltoniano $H$ usando una computadora cuántica para preparar estados de prueba y una clásica para optimizar sus parámetros.

$$E(\theta) = \langle \psi(\theta) | H | \psi(\theta) \rangle \ge E_0$$

## Componentes
1. **Hamiltoniano ($H$):** Suma ponderada de cadenas de Pauli, ej. para $H_2$ en 2 qubits:
   $$H = c_0 I + c_1 Z_0 + c_2 Z_1 + c_3 Z_0 Z_1 + c_4 X_0 X_1$$
2. **Ansatz $|\psi(\theta)\rangle = U(\theta)|0\rangle^{\otimes n}$:** Circuito parametrizado (ej. *Hardware-Efficient Ansatz* con rotaciones $R_y$, $R_z$ y entrelazamiento `CNOT`).
3. **Medición:** Se descompone $H$ en términos de Pauli. Para medir $X_0 X_1$, se aplica $H$ (Hadamard) a cada qubit antes de medir en la base computacional $Z$.
4. **Optimizador clásico:** COBYLA, SPSA (ideal con ruido), BFGS o gradiente por *parameter-shift*.

## Preguntas frecuentes de entrevista
* **¿Por qué VQE funciona mejor en hardware NISQ que QPE (Quantum Phase Estimation)?**
  QPE requiere circuitos muy profundos con evolución temporal controlada ($e^{-iHt}$), mientras que VQE intercambia profundidad de circuito por un mayor número de mediciones y ejecuciones cortas.
* **¿Qué es la mitigación de errores?**
  Técnicas como *Zero-Noise Extrapolation (ZNE)* o *Readout Error Mitigation* para corregir sesgos en $\langle H \rangle$ sin necesitar qubits lógicos completos.
