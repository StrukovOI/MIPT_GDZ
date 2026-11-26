import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import PchipInterpolator

# Настройка шрифтов в стиле МФТИ
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman', 'DejaVu Serif']
plt.rcParams['axes.unicode_minus'] = False

# Исходные данные
I = np.array([0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.7, 1.8, 2.0, 2.2,
              2.4, 2.6, 2.7, 2.8, 2.9, 3.0, 3.04, 3.09, 3.15, 3.2, 3.3, 3.4,
              3.5, 3.6, 3.7, 3.8, 4.0, 4.2, 4.4])
N = np.array([2.359, 2.479, 2.249, 2.789, 4.989, 6.128, 7.638, 7.878, 8.348,
              8.448, 6.958, 6.578, 4.659, 4.049, 3.149, 2.869, 3.329, 4.249,
              4.489, 5.458, 4.709, 4.919, 2.439, 1.57, 1.38, 1.1, 1.869, 2.339,
              2.309, 1.72, 1.06])

# Сортировка по току (на случай, если данные перемешаны)
sort_idx = np.argsort(I)
I = I[sort_idx]
N = N[sort_idx]

# PCHIP-интерполяция (без осцилляций между точками)
I_smooth = np.linspace(I.min(), I.max(), 500)
pchip = PchipInterpolator(I, N)
N_smooth = pchip(I_smooth)

# Построение графика
fig, ax = plt.subplots(figsize=(11, 6))

# Плавная линия (PCHIP)
ax.plot(I_smooth, N_smooth, 'b-', linewidth=1.8)

# Экспериментальные точки с погрешностью по оси X (±0,04 А)
ax.errorbar(I, N, xerr=0.04, fmt='o', color='black', markersize=4,
            capsize=2.5, elinewidth=0.8, label='Экспериментальные точки', zorder=5)

# Отметка пиков
# peak1_idx = np.argmax(N)
# peak2_idx = np.argmax(N[(I > 2.5) & (I < 3.5)]) + np.sum(I <= 2.5)
# ax.plot(I[peak1_idx], N[peak1_idx], 'r^', markersize=9, zorder=6,
#         label=f'Пик 1 (K-конверсия): I = {I[peak1_idx]:.2f} А')
# ax.plot(I[peak2_idx], N[peak2_idx], 'gs', markersize=9, zorder=6,
#         label=f'Пик 2 (L-конверсия): I = {I[peak2_idx]:.2f} А')

# Оформление
ax.set_xlabel('Ток магнитной линзы $I$, А', fontsize=13)
ax.set_ylabel('Скорость счёта $N$, 1/с', fontsize=13)
# ax.set_title('Энергетический спектр β-частиц $^{137}$Cs', fontsize=14, fontweight='bold')
ax.grid(True, linestyle='--', alpha=0.6)
ax.legend(fontsize=10, loc='upper right')
ax.set_xlim(0, 4.6)
ax.set_ylim(0, 9.5)

plt.tight_layout()
plt.show()

# print(f"Пик 1 (K-конверсия): I = {I[peak1_idx]:.2f} А, N = {N[peak1_idx]:.3f} 1/с")
# print(f"Пик 2 (L-конверсия): I = {I[peak2_idx]:.2f} А, N = {N[peak2_idx]:.3f} 1/с")