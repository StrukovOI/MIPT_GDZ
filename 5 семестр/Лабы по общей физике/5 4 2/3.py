import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import PchipInterpolator

# Настройка шрифтов
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman', 'DejaVu Serif']
plt.rcParams['axes.unicode_minus'] = False

# Исходные данные
I = np.array([0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.7, 1.8, 2.0, 2.2,
              2.4, 2.6, 2.7, 2.8, 2.9, 3.0, 3.04, 3.09, 3.15, 3.2, 3.3, 3.4,
              3.5, 3.6, 3.7, 3.8, 4.0, 4.2, 4.4])
N_изм = np.array([2.359, 2.479, 2.249, 2.789, 4.989, 6.128, 7.638, 7.878, 8.348,
                  8.448, 6.958, 6.578, 4.659, 4.049, 3.149, 2.869, 3.329, 4.249,
                  4.489, 5.458, 4.709, 4.919, 2.439, 1.57, 1.38, 1.1, 1.869, 2.339,
                  2.309, 1.72, 1.06])

# Калибровка: конверсионный пик при I_конв = 3.12 А, pc = 1013.5 кэВ
I_конв = 3.12  # А
pc_конв = 1013.5  # кэВ

# Константа калибровки
k = pc_конв / I_конв  # кэВ/(с·А)
print(f"Константа калибровки k = {k:.3f} кэВ/(с·А)")

# Пересчёт тока в импульс и энергию
pc = k * I  # кэВ
m_e_c2 = 511.0  # кэВ (энергия покоя электрона)
E = np.sqrt(pc**2 + m_e_c2**2) - m_e_c2  # кинетическая энергия, кэВ

# Вычитание фона
N_фон = 2.1695  # 1/с
N_ист = N_изм - N_фон

# Сортировка по энергии
sort_idx = np.argsort(E)
E = E[sort_idx]
N_ист = N_ист[sort_idx]
I = I[sort_idx]

# PCHIP-интерполяция для плавной кривой
E_smooth = np.linspace(E.min(), E.max(), 500)
pchip = PchipInterpolator(E, N_ист)
N_smooth = pchip(E_smooth)

# Построение графика
fig, ax = plt.subplots(figsize=(11, 6))

# Плавная линия
ax.plot(E_smooth, N_smooth, 'b-', linewidth=1.8, label='PCHIP-интерполяция')

# Экспериментальные точки (только с N_ист > 0)
mask_pos = N_ист > 0
ax.errorbar(E[mask_pos], N_ист[mask_pos], xerr=0, yerr=0, fmt='o', color='black', 
            markersize=4, label='Экспериментальные точки', zorder=5)

# Отметка конверсионного пика
E_конв = np.sqrt(pc_конв**2 + m_e_c2**2) - m_e_c2
ax.axvline(E_конв, color='red', linestyle='--', linewidth=1.5, 
           label=f'K-конверсионный пик: E = {E_конв:.0f} кэВ')
ax.plot(E_конв, pchip(E_конв), 'r^', markersize=9, zorder=6)

# Оформление
ax.set_xlabel('Кинетическая энергия электрона $E$, кэВ', fontsize=13)
ax.set_ylabel('Счётная скорость $N_{\\text{ист}}$, 1/с', fontsize=13)
ax.set_title('Энергетический спектр $\\beta$-частиц $^{137}$Cs (с учётом фона и калибровки)', 
             fontsize=14, fontweight='bold')
ax.grid(True, linestyle='--', alpha=0.6)
ax.legend(fontsize=10, loc='upper right')
ax.set_xlim(0, 1200)
ax.set_ylim(-0.5, 7)

plt.tight_layout()
plt.show()

print(f"\nКонверсионный пик: E_конв = {E_конв:.1f} кэВ")
print(f"Максимальная энергия в данных: E_max = {E.max():.1f} кэВ")
print(f"Число точек с N_ист > 0: {np.sum(mask_pos)} из {len(N_ист)}")