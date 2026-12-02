# 03. QML (Quantum Machine Learning)

## Idea central
Usar circuitos cuánticos parametrizados (PQC) como modelos entrenables o como *feature maps* para proyectar datos clásicos a un espacio de Hilbert exponencialmente grande.

## Flujo de una Red Neuronal Cuántica (PQC)
1. **Data Encoding (Feature Map):** Codificar un vector clásico $x$ en un estado cuántico $|x\rangle = U_\phi(x)|0\rangle$.
   * *Angle Encoding:* usar $R_y(x_i)$ o $R_x(x_i)$ (1 qubit por característica).
   * *Amplitude Encoding:* codificar $2^n$ características en las amplitudes de $n$ qubits.
2. **Circuito Variacional $W(\theta)$:** Capas de rotaciones parametrizadas + entrelazamiento (`CNOT` / `CZ`).
3. **Predicción:** Valor esperado de un observable, ej. $f(x; \theta) = \langle 0 | U_\phi^\dagger(x) W^\dagger(\theta) Z_0 W(\theta) U_\phi(x) | 0 \rangle$.

## Regla del Parameter-Shift
Permite calcular gradientes **exactos** en hardware cuántico real sin diferencias finitas:

$$\frac{\partial f(\theta)}{\partial \theta_k} = \frac{f(\theta_k + \frac{\pi}{2}) - f(\theta_k - \frac{\pi}{2})}{2}$$

## Preguntas frecuentes de entrevista
* **¿Qué son los Barren Plateaus?**
  Fenómeno donde la varianza del gradiente decrece exponencialmente con el número de qubits en circuitos aleatorios profundos, haciendo imposible el entrenamiento.
* **¿Cómo se mitigan?**
  Usando *ansätze* locales y poco profundos, inicialización estructurada o *Quantum Convolutional Neural Networks (QCNN)*.
