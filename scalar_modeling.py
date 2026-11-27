"""
Лабораторна робота № 2. Модуль 1.
Аналітичне моделювання нелінійного сигналу (Варіант 1) та розрахунок комплексного імпедансу.
Освітній компонент: Програмування на Python.
"""

import math
import cmath
import sys

def compute_model_function(x: float, y: float) -> float:
    """
    Обчислює миттєве значення функції за формулою Варіанта 1:
    f(x, y) = e^{-(x+y)} * sqrt(x^3 + ln(1 + y^2)) + cos^2(x * y)
    """
    if x < 0 and x**3 + math.log(1.0 + y**2) < 0:
        raise ValueError("Підкореневий вираз не може бути від'ємним для дійсних чисел.")
    
    term1 = math.exp(-(x + y)) * math.sqrt(x**3 + math.log(1.0 + y**2))
    term2 = math.cos(x * y) ** 2
    return term1 + term2

def compute_rlc_impedance(r_resistance: float, l_inductance: float, c_capacitance: float, frequency_hz: float) -> complex:
    """
    Обчислює комплексний опір (імпеданс) послідовного RLC-контуру:
    Z = R + j * (omega * L - 1 / (omega * C)), де omega = 2 * pi * f
    """
    if frequency_hz <= 0.0 or c_capacitance <= 0.0 or l_inductance <= 0.0:
        raise ValueError("Фізичні параметри L, C та частота f повинні бути строго більшими за нуль.")
    
    omega = 2.0 * math.pi * frequency_hz
    reactance_l = omega * l_inductance
    reactance_c = 1.0 / (omega * c_capacitance)
    total_reactance = reactance_l - reactance_c
    
    impedance = complex(r_resistance, total_reactance)
    return impedance

def main() -> None:
    """Головна точка входу для демонстрації аналітичних скалярних обчислень."""
    print("=" * 80)
    print(f"{'АНАЛІТИЧНЕ МОДЕЛЮВАННЯ ТА ОБЧИСЛЕННЯ СКАЛЯРНИХ ДАНИХ (ВАРІАНТ 1)':^80}")
    print("=" * 80)
    
    # 1. Розрахунок аналітичної моделі
    x_val = 1.5
    y_val = 2.0
    result_val = compute_model_function(x_val, y_val)
    
    # Еталонне значення для перевірки точності IEEE 754
    reference_val = math.exp(-(x_val + y_val)) * math.sqrt(x_val**3 + math.log(1.0 + y_val**2)) + math.cos(x_val * y_val) ** 2
    is_accurate = math.isclose(result_val, reference_val, rel_tol=1e-9, abs_tol=1e-12)
    
    print(f"Параметр X:                      {x_val:.3f}")
    print(f"Параметр Y:                      {y_val:.3f}")
    print(f"Розраховане значення функції:    {result_val:.8f}")
    print(f"Еталонне значення перевірки:     {reference_val:.8f}")
    print(f"Точність IEEE 754 (isclose):     {str(is_accurate).upper()} (rel_tol=1e-9)")
    print("-" * 80)
    
    # 2. Розрахунок комплексного імпедансу RLC кола
    r_val = 100.0
    l_val = 0.05
    c_val = 10.0e-6
    freq_val = 200.0
    
    z_complex = compute_rlc_impedance(r_val, l_val, c_val, freq_val)
    z_magnitude, z_phase_rad = cmath.polar(z_complex)
    z_phase_deg = math.degrees(z_phase_rad)
    
    print(f"{'РОЗРАХУНОК КОМПЛЕКСНОГО ІМПЕДАНСУ RLC-КОНТУРУ':^80}")
    print("-" * 80)
    print(f"Параметри кола: R = {r_val:.1f} Ом, L = {l_val * 1e3:.1f} мГн, C = {c_val * 1e6:.1f} мкФ, f = {freq_val:.1f} Гц")
    print(f"Комплексний імпеданс Z:          {z_complex.real:.3f} + {z_complex.imag:.3f}j Ом")
    print(f"Активний опір Re(Z):             {z_complex.real:.3f} Ом")
    print(f"Реактивний опір Im(Z):           {z_complex.imag:.3f} Ом")
    print(f"Повний модуль імпедансу |Z|:     {z_magnitude:.3f} Ом")
    print(f"Фазовий кут зсуву (Arg Z):       {z_phase_deg:.3f} град ({z_phase_rad:.4f} рад)")
    print("=" * 80)

if __name__ == "__main__":
    main()