import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import make_interp_spline

# ========== ДАННЫЕ ==========
Ia_values = [1.15, 1.25, 1.35, 1.45, 1.55, 1.65]  # Ток накачки, А
widths = [6.78, 5.02, 4.78, 5.18, 4.91, 4.59]      # Ширина зоны захвата, А

# Погрешности
dIa = 0.01    # Погрешность по току накачки, А
dWidth = 0.14 # Погрешность ширины зоны захвата, А

# ========== ПОСТРОЕНИЕ ГРАФИКА ==========
plt.figure(figsize=(10, 7))

# Точки с погрешностями
plt.errorbar(Ia_values, widths, xerr=dIa, yerr=dWidth,
             fmt='o', color='blue', markersize=8,
             capsize=5, capthick=1.5, linewidth=1.5,
             label='Экспериментальные данные', zorder=5)

# # Плавное соединение точек кубическим сплайном
# Ia_smooth = np.linspace(min(Ia_values), max(Ia_values), 300)
# spl = make_interp_spline(Ia_values, widths, k=3)
# widths_smooth = spl(Ia_smooth)

# plt.plot(Ia_smooth, widths_smooth, 'r-', linewidth=2.5,
#          label='Плавная интерполяция', zorder=3)

# Подписи значений
for Ia, w in zip(Ia_values, widths):
    plt.annotate(f'{w:.2f}', (Ia, w), textcoords='offset points',
                 xytext=(0, 12), ha='center', fontsize=10, fontweight='bold')

plt.xlabel('Ток накачки $I_a$, А', fontsize=13)
plt.ylabel('Ширина зоны захвата $\\Delta I_{НЭ}$, А', fontsize=13)
# plt.title('Зависимость ширины зоны захвата от тока накачки', fontsize=14, fontweight='bold')
plt.legend(fontsize=11, loc='upper right')
plt.grid(True, alpha=0.3)
plt.xlim(1.10, 1.70)
plt.ylim(4.0, 7.5)
plt.tight_layout()
plt.savefig('lock_in_zone_vs_Ia.png', dpi=150, bbox_inches='tight')
plt.show()