import numpy as np
import matplotlib.pyplot as plt

x_wide = np.linspace(-7, 10.5, 3000)
N_values = [3, 10, 30]
a0 = 18 / 7

# исходная функция
def f_base(x):
    return np.floor(x)

# 1. общий ряд

# периодическое продолжение
def f_general_periodic(x):
    return f_base(x % 3.5)

# частичная сумма общего ряда
def partial_general(x, N):
    result = a0 / 2
    T = 3.5
    L = T / 2
    for n in range(1, N + 1):
        k = np.pi * n / L
        a_n = -(np.sin(k) + np.sin(2 * k) + np.sin(3 * k)) / (np.pi * n)
        b_n = (np.cos(k) + np.cos(2 * k) + np.cos(3 * k) - 3) / (np.pi * n)
        result += a_n * np.cos(k * x) + b_n * np.sin(k * x)
    return result

plt.figure(figsize=(10, 5))
plt.plot(x_wide, f_general_periodic(x_wide), 'red', linewidth=3, alpha=0.6, label="Периодическое продолжение f(x)")
for N in N_values:
    plt.plot(x_wide, partial_general(x_wide, N), label=f"N = {N}")
plt.title("Общий ряд Фурье")
plt.legend()
plt.grid(True)
plt.show()

# 2. ряд по косинусам

# четное продолжение
def f_even_periodic(x):
    T = 7
    x_mod = x % T
    mask = x_mod > 3.5
    x_mod[mask] = 7 - x_mod[mask]
    return f_base(x_mod)

# частичная сумма ряда по косинусам
def partial_cos(x, N):
    result = a0 / 2
    T = 7
    L = T / 2
    for n in range(1, N + 1):
        k = np.pi * n / L
        a_n = -2 * (np.sin(k) + np.sin(2 * k) + np.sin(3 * k)) / (np.pi * n)
        result += a_n * np.cos(k * x)
    return result

plt.figure(figsize=(10, 5))
plt.plot(x_wide, f_even_periodic(x_wide), 'red', linewidth=3, alpha=0.6, label="Четное продолжение f(x)")
for N in N_values:
    plt.plot(x_wide, partial_cos(x_wide, N), label=f"N = {N}")
plt.title("Ряд Фурье по косинусам")
plt.legend(loc='upper left')
plt.grid(True)
plt.show()

# 3. по синусам

# нечетное продолжение
def f_odd_periodic(x):
    T = 7
    x_mod = x % T
    res = np.zeros_like(x_mod)
    mask1 = (x_mod <= 3.5)
    res[mask1] = f_base(x_mod[mask1])
    mask2 = (x_mod > 3.5)
    res[mask2] = -f_base(7 - x_mod[mask2])
    return res

# частичная сумма ряда по синусам
def partial_sin(x, N):
    result = 0
    T = 7
    L = T / 2
    for n in range(1, N + 1):
        k = np.pi * n / L
        b_n = 2 * (np.cos(k) + np.cos(2 * k) + np.cos(3 * k) - 3 * (-1) ** n) / (np.pi * n)
        result += b_n * np.sin(k * x)
    return result

plt.figure(figsize=(10, 5))
plt.plot(x_wide, f_odd_periodic(x_wide), 'red', linewidth=3, alpha=0.6, label="Нечетное продолжение f(x)")
for N in N_values:
    plt.plot(x_wide, partial_sin(x_wide, N), label=f"N = {N}")
plt.title("Ряд Фурье по синусам")
plt.legend()
plt.grid(True)
plt.show()