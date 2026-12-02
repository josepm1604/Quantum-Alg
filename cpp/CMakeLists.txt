cmake_minimum_required(VERSION 3.16)
project(quantum_hybrid_algorithms LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

add_compile_options(-Wall -Wextra -Wpedantic)

include_directories(include)

add_executable(vqe src/vqe.cpp)
add_executable(qaoa src/qaoa.cpp)
add_executable(qml src/qml.cpp)
add_executable(annealing src/annealing.cpp)
add_executable(deutsch_jozsa src/deutsch_jozsa.cpp)
add_executable(bernstein_vazirani src/bernstein_vazirani.cpp)
add_executable(grover src/grover.cpp)

enable_testing()
add_executable(test_all tests/test_all.cpp)
add_test(NAME QuantumHybridTests COMMAND test_all)
