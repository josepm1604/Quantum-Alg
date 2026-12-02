# Quantum Hybrid Algorithms (Python & C++20)

Repositorio de estudio e implementación desde cero de algoritmos cuánticos e híbridos clave para la era NISQ:

1. **VQE** (*Variational Quantum Eigensolver*)
2. **QAOA** (*Quantum Approximate Optimization Algorithm*)
3. **QML** (*Quantum Machine Learning* — PQC + Parameter-Shift Rule)
4. **Quantum Annealing** (*Simulated Quantum Annealing* / Ising Transversal para QUBO)

Diseñado sin dependencias externas obligatorias (Python estándar + C++20 estándar) para entender el álgebra lineal, la evolución de estados y el bucle clásico-cuántico por dentro.

## Estructura del proyecto

```text
quantum-hybrid-algorithms/
├── docs/                   # Notas de estudio y preguntas de entrevista
│   ├── 01-vqe.md
│   ├── 02-qaoa.md
│   ├── 03-qml.md
│   └── 04-annealing.md
├── python/                 # Implementación en Python 3 (stdlib)
│   ├── qsim.py             # Simulador statevector ligero
│   ├── vqe.py
│   ├── qaoa.py
│   ├── qml.py
│   ├── annealing.py
│   └── tests/test_algorithms.py
└── cpp/                    # Implementación en C++20 (STL + CMake)
    ├── CMakeLists.txt
    ├── include/qsim.hpp
    ├── src/
    │   ├── vqe.cpp
    │   ├── qaoa.cpp
    │   ├── qml.cpp
    │   └── annealing.cpp
    └── tests/test_all.cpp
```

## Cómo ejecutar

### Python
```bash
python3 python/vqe.py
python3 python/qaoa.py
python3 python/qml.py
python3 python/annealing.py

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

# Pruebas unitarias
ctest --test-dir cpp/build --output-on-failure
```
