# Quantum Hybrid Algorithms (Python & C++20)

Repositorio de estudio e implementación desde cero de algoritmos cuánticos e híbridos clave para la era NISQ:

1. **VQE** (*Variational Quantum Eigensolver*)
2. **QAOA** (*Quantum Approximate Optimization Algorithm*)
3. **QML** (*Quantum Machine Learning* — PQC + Parameter-Shift Rule)
4. **Quantum Annealing** (*Simulated Quantum Annealing* / Ising Transversal para QUBO)
5. **Deutsch-Jozsa** (clasificación constante vs. balanceada en 1 consulta)
6. **Bernstein-Vazirani** (recuperación de cadena oculta en 1 consulta)
7. **Grover** (búsqueda no estructurada con amplificación de amplitud en $O(\sqrt{N})$)

Diseñado sin dependencias externas obligatorias (Python estándar + C++20 estándar) para entender el álgebra lineal, la evolución de estados y el bucle clásico-cuántico por dentro.

## Estructura del proyecto

```text
quantum-hybrid-algorithms/
├── docs/                   # Notas de estudio y preguntas de entrevista
│   ├── 01-vqe.md
│   ├── 02-qaoa.md
│   ├── 03-qml.md
│   ├── 04-annealing.md
│   ├── 05-deutsch-jozsa.md
│   ├── 06-bernstein-vazirani.md
│   └── 07-grover.md
├── python/                 # Implementación en Python 3 (stdlib)
│   ├── qsim.py             # Simulador statevector ligero
│   ├── vqe.py
│   ├── qaoa.py
│   ├── qml.py
│   ├── annealing.py
│   ├── deutsch_jozsa.py
│   ├── bernstein_vazirani.py
│   ├── grover.py
│   └── tests/test_algorithms.py
└── cpp/                    # Implementación en C++20 (STL + CMake)
    ├── CMakeLists.txt
    ├── include/qsim.hpp
    ├── src/
    │   ├── vqe.cpp
    │   ├── qaoa.cpp
    │   ├── qml.cpp
    │   ├── annealing.cpp
    │   ├── deutsch_jozsa.cpp
    │   ├── bernstein_vazirani.cpp
    │   └── grover.cpp
    └── tests/test_all.cpp
```

## Cómo ejecutar

### Python
```bash
python3 python/vqe.py
python3 python/qaoa.py
python3 python/qml.py
python3 python/annealing.py
python3 python/deutsch_jozsa.py
python3 python/bernstein_vazirani.py
python3 python/grover.py

# Pruebas unitarias
python3 -m unittest discover -s python/tests -v
```

### C++20
```bash
cmake -S cpp -B cpp/build -DCMAKE_BUILD_TYPE=Release
cmake --build cpp/build -j

./cpp/build/vqe
./cpp/build/qaoa
./cpp/build/qml
./cpp/build/annealing
./cpp/build/deutsch_jozsa
./cpp/build/bernstein_vazirani
./cpp/build/grover

# Pruebas unitarias
ctest --test-dir cpp/build --output-on-failure
```
