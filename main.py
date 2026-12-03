"""Головний модуль запуску чисельного інтегрування."""

import math

from integrators import (
    RectangleIntegrator,
    SimpsonIntegrator,
    TrapezoidIntegrator,
)


def target_function(x):
    """Підінтегральна функція згідно з індивідуальним варіантом."""
    return math.exp(math.sin(x))

def test_function(x):
    """Функція звірки з методичкою"""
    if abs(x)<1e-8:  # Розкриття невизначеності 0/0 при x -> 0 
        return -0.5
    return (math.cos(x)-1)/x**2

def main():
    """Точка входу програми."""
    params={"a":0, "b":1, "n_max": 8}  # Межі інтегрування та ліміт розбиттів 
    # Створення екземплярів інтеграторів
    integratorz=[RectangleIntegrator.from_dict(target_function, params),
                 TrapezoidIntegrator.from_dict(target_function, params),
                 SimpsonIntegrator.from_dict(target_function, params)]
    for eps in (0.0002, 0.00002):  # Перебір заданих рівнів точності
        print(f"Точність = {eps} \n")
        for integrator in integratorz:
            print(integrator)  # Вивід опису поточного інтегратора  
            res, n_min, err=integrator.adaptive_integrate(eps=eps)  # Адаптивний розрахунок 
            print(f"Уточнений результат: {res:.7f} (n_min = {n_min}, похибка ≈ {err:.2e})\n")

if __name__ == "__main__":
    main()  # Запуск розрахунку для індивідуального варіанта 

def test():
    params={"a":0, "b":1, "n_max": 8}  # Межі інтегрування та ліміт розбиттів 
    # Створення екземплярів інтеграторів
    integratorz=[RectangleIntegrator.from_dict(test_function, params),
                 TrapezoidIntegrator.from_dict(test_function, params),
                 SimpsonIntegrator.from_dict(test_function, params)]
    print(f"{'-'*70}\n{'Інтегрування тестової функції':>50}\n{'-'*70}\n")
    for eps in (0.0002, 0.00002):  # Перебір заданих рівнів точності 
        print(f"Точність = {eps} \n")
        for integrator in integratorz:
            print(integrator)  # Вивід опису поточного інтегратора 
            res, n_min, err=integrator.adaptive_integrate(eps=eps)  # Адаптивний розрахунок
            print(f"Уточнений результат: {res:.7f} (n_min = {n_min}, похибка ≈ {err:.2e})\n")

run_test=True
if run_test==1:
    test()