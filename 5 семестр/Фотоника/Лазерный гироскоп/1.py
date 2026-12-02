import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import make_interp_spline
from scipy.interpolate import UnivariateSpline

# ========== ДАННЫЕ ==========
data_115 = {
    'I': [-14.55, -12.55, -11.38, -10.37, -9.41, -8.52, -7.5, -6.54, -5.53, -4.45, -3.99, -3.4, -2.96, -2.76, 0, 4, 5.62, 5.76, 5.97, 6.18, 6.41, 6.73, 7.05, 7.56, 7.88, 8.39, 9.15, 9.77, 11.23, 12.32, 13.03, 13.85, 12.63, 11.71, 10.15, 9.07, 8.11, 7.05, 5.92, 5.04, 4.02, -4.5, -5.03],
    'f': [-2725, -2300, -2055, -1830, -1615, -1425, -1205, -1010, -780, -530, -455, -330, -230, 0, 0, 0, 740, 790, 870, 920, 990, 1060, 1150, 1260, 1300, 1410, 1540, 1670, 1970, 2200, 2350, 2530, 2310, 2100, 1780, 1560, 1340, 1100, 820, 570, 0, 0, -685]
}

data_1151 = {
    'I': [-14.55, -12.55, -11.38, -10.37, -9.41, -8.52, -7.5, -6.54, -5.53, -4.45, 
          -3.99, -3.4, -2.96, -2.76, 0, 4.02, 5.04, 5.92, 7.05, 8.11, 
          9.07, 10.15, 11.23, 11.71, 12.32, 12.63],
    'f': [-2725, -2300, -2055, -1830, -1615, -1425, -1205, -1010, -780, -530, 
          -455, -330, -230, 0, 0, 0, 570, 820, 1100, 1340, 
          1560, 1780, 1970, 2100, 2200, 2310]
}

data_1152 = {
    'I': [0, 5.4, 5.62, 5.76, 5.97, 6.18, 6.41, 6.73, 7.05, 7.56, 7.88, 8.39, 9.15, 9.77, 11.23],
    'f': [0, 0, 740, 790, 870, 920, 990, 1060, 1150, 1260, 1300, 1410, 1540, 1670, 1970]
}

data_115_orth = {
    'I': [-14.54, -12.93, -12, -11.02, -10.09, -9.51, -9.05, -8.34, -7.92, -7.45, 
          -7.02, -6.52, -6.01, -5.54, -5.01, -4.46, -3.98, -3.67, -3.03, -2.63, 
          0, 3.7, 4.01, 4.55, 5.03, 5.48, 6.03, 7.03, 7.94, 9.08, 10.07, 11.15, 13.87],
    'f': [2430, 2140, 1980, 1810, 1620, 1500, 1390, 1220, 1130, 1020, 
          905, 790, 680, 605, 500, 410, 350, 295, 180, 0, 
          0, 0, -315, -455, -585, -690, -820, -1035, -1235, -1450, -1640, -1830, -2320]
}
data_125 = {
    'I': [-14.59, -13.23, -12.03, -11.01, -10.06, -9.02, -8.45, -8.04, -7.5, -7.08, 
          -6.54, -6.01, -5.54, -4.97, -4.53, -4.07, -3.54, -3.2, -2.92, -2.65, 
          0, 2.37, 2.68, 3.03, 3.52, 4.08, 4.49, 5.01, 5.54, 6.03, 6.49, 7.06, 
          7.91, 9.04, 10.38, 12.12, 13.92],
    'f': [-2760, -2470, -2250, -2040, -1840, -1615, -1490, -1390, -1265, -1145, 
          -1015, -895, -795, -680, -610, -510, -375, -270, -185, 0, 
          0, 0, 155, 270, 420, 575, 665, 785, 880, 965, 1045, 1165, 
          1340, 1580, 1870, 2215, 2575]
}

data_135 = {
    'I': [-14.62, -13.19, -12.04, -11.17, -10.07, -9.04, -8.03, -7.49, -7.04, -6.47, 
          -5.96, -5.46, -4.99, -4.45, -4.01, -3.48, -3.01, -2.7, 0, 2.08, 
          2.71, 3.02, 3.54, 4.06, 4.48, 4.97, 5.56, 5.96, 6.51, 7.01, 7.49, 8.05, 
          9.04, 10.05, 11.06, 12.03, 12.99, 13.94],
    'f': [-2770, -2460, -2240, -2070, -1850, -1640, -1430, -1320, -1220, -1105, 
          -990, -890, -780, -645, -535, -385, -240, 0, 0, 0, 
          215, 230, 310, 445, 545, 680, 840, 950, 1062, 1165, 1275, 1400, 
          1605, 1820, 2035, 2240, 2440, 2640]
}

data_145 = {
    'I': [-13.27, -11.68, -10.05, -9.08, -8.12, -7.08, -6.47, -6.05, -5.46, -5.01, 
          -4.52, -4.06, -3.46, -2.98, 0, 2.2, 2.61, 2.99, 3.52, 4, 
          4.52, 4.97, 5.34, 6.05, 7.04, 8.03, 8.91, 9.81, 10.81, 12.56, 13.97],
    'f': [-2560, -2240, -1890, -1690, -1480, -1230, -1070, -970, -810, -685, 
          -560, -420, -220, 0, 0, 0, 190, 300, 455, 570, 
          700, 790, 870, 1030, 1230, 1430, 1610, 1790, 2000, 2360, 2630]
}

data_155 = {
    'I': [-14.66, -13.04, -11.27, -9.74, -8.84, -7.89, -6.97, -6.51, -5.98, -5.42, 
          -4.98, -4.49, -3.97, -3.5, -2.96, -2.78, 0, 2.13, 2.5, 3.06, 
          3.52, 4.04, 4.56, 5.04, 5.46, 5.98, 6.53, 7.14, 7.9, 8.99, 10.04, 11.57, 13.94],
    'f': [-2830, -2510, -2140, -1825, -1635, -1445, -1240, -1135, -1015, -870, 
          -755, -615, -455, -290, -140, 0, 0, 0, 200, 355, 
          470, 595, 720, 820, 915, 1025, 1140, 1270, 1430, 1660, 1880, 2200, 2680]
}

data_165 = {
    'I': [-14.67, -12.95, -11.25, -10.05, -8.86, -7.95, -7.04, -6.11, -5.51, -5.05, 
          -4.34, -3.78, -3.23, -2.73, -2.35, 0, 2.24, 2.56, 3.02, 3.57, 
          4.09, 4.57, 5.47, 5.99, 6.58, 7.58, 8.3, 9.5, 10.74, 12.53, 13.98],
    'f': [-2860, -2520, -2140, -1895, -1630, -1435, -1215, -1005, -860, -745, 
          -560, -405, -260, -120, 0, 0, 0, 165, 300, 470, 
          615, 740, 945, 1070, 1205, 1420, 1565, 1820, 2070, 2450, 2730]
}
# ========== УЛУЧШЕННАЯ ФУНКЦИЯ ПОСТРОЕНИЯ ==========

def build_curve_smooth(I, f, n_spline=500):
    """
    Разбивает данные на монотонные ветви, сортирует каждую,
    применяет сплайн к активным участкам, зону захвата соединяет прямой.
    Одиночные нулевые точки между зоной захвата и ветвью включаются в плато.
    """
    I = np.array(I, dtype=float)
    f = np.array(f, dtype=float)
    
    # Находим индексы зоны захвата (f ≈ 0)
    is_zero = np.abs(f) < 1.0
    
    # Разбиваем на сегменты: активные (f ≠ 0) и нулевые (f = 0)
    segments = []
    start = 0
    for i in range(1, len(I)):
        if is_zero[i] != is_zero[start]:
            seg_type = 'zero' if is_zero[start] else 'active'
            segments.append((seg_type, start, i - 1))
            start = i
    seg_type = 'zero' if is_zero[start] else 'active'
    segments.append((seg_type, start, len(I) - 1))
    
    X_total, Y_total = [], []
    
    for seg_type, s, e in segments:
        I_seg = I[s:e+1]
        f_seg = f[s:e+1]
        
        if seg_type == 'zero':
            # Зона захвата — прямая линия
            X_total.extend(I_seg.tolist())
            Y_total.extend(f_seg.tolist())
        else:
            # Активная ветвь — сортируем по I и применяем сплайн
            sort_idx = np.argsort(I_seg)
            I_sorted = I_seg[sort_idx]
            f_sorted = f_seg[sort_idx]
            
            # Удаляем дубликаты по I
            unique_mask = np.diff(I_sorted, prepend=I_sorted[0]-1) > 0.01
            I_unique = I_sorted[unique_mask]
            f_unique = f_sorted[unique_mask]






            # if len(I_unique) >= 4:
            #     # s - фактор сглаживания. Подберите его: 
            #     # s=0 означает точную интерполяцию (как у вас было), 
            #     # s>0 позволяет кривой не проходить строго через точки.
            #     # Начните с s = len(I_unique) * (разброс шума)^2
            #     spl = UnivariateSpline(I_unique, f_unique, k=3, s=10000) 
                
            #     I_smooth = np.linspace(I_unique[0], I_unique[-1], n_spline)
            #     f_smooth = spl(I_smooth)
                
            #     X_total.extend(I_smooth.tolist())
            #     Y_total.extend(f_smooth.tolist())

            
            
            if len(I_unique) >= 4:
                # Сплайн с кубической интерполяцией
                spl = make_interp_spline(I_unique, f_unique, k=3)
                I_smooth = np.linspace(I_unique[0], I_unique[-1], n_spline)
                f_smooth = spl(I_smooth)
                X_total.extend(I_smooth.tolist())
                Y_total.extend(f_smooth.tolist())

            else:
                # Мало точек — прямая
                X_total.extend(I_unique.tolist())
                Y_total.extend(f_unique.tolist())
    
    return np.array(X_total), np.array(Y_total)


def plot_char(I, f, color, label, title, filename):
    X, Y = build_curve_smooth(I, f)
    plt.figure(figsize=(10, 7))
    plt.plot(X, Y, color=color, linewidth=2.5, label=label, zorder=2)
    plt.scatter(I, f, color=color, s=40, zorder=5, edgecolors='black', linewidths=0.5)
    plt.axhline(0, color='gray', linewidth=0.8, linestyle='--', alpha=0.7)
    plt.axvline(0, color='gray', linewidth=0.8, linestyle='--', alpha=0.7)
    plt.xlabel('Ток в катушках НЭ, А', fontsize=13)
    plt.ylabel('Частота биений, Гц', fontsize=13)
    plt.title(title, fontsize=14, fontweight='bold')
    plt.legend(fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(filename, dpi=150, bbox_inches='tight')
    plt.show()


# ========== ПОСТРОЕНИЕ ГРАФИКОВ ==========

# 1.15 А — нарастание
# plot_char(data_115['I'][:31], data_115['f'][:31], 'tab:blue',
#           'Нарастание тока', 'Выходная характеристика, I_a = 1,15 А (нарастание)',
#           'char_115_up.png')

# # 1.15 А — убывание (гистерезис)
# plot_char(data_115['I'][31:], data_115['f'][31:], 'tab:red',
#           'Убывание тока', 'Выходная характеристика, I_a = 1,15 А (убывание)',
#           'char_115_down.png')

# # Ортогональная мода
# plot_char(data_115_orth['I'], data_115_orth['f'], 'tab:cyan',
#           'Ортогональная мода', 'Выходная характеристика, ортогональная мода (I_a = 1,15 А)',
#           'char_115_orth.png')

# # Остальные токи
# plot_char(data_125['I'], data_125['f'], 'tab:green',
#           'I_a = 1,25 А', 'Выходная характеристика, I_a = 1,25 А', 'char_125.png')

# plot_char(data_135['I'], data_135['f'], 'tab:orange',
#           'I_a = 1,35 А', 'Выходная характеристика, I_a = 1,35 А', 'char_135.png')

# plot_char(data_145['I'], data_145['f'], 'tab:red',
#           'I_a = 1,45 А', 'Выходная характеристика, I_a = 1,45 А', 'char_145.png')

# plot_char(data_155['I'], data_155['f'], 'tab:purple',
#           'I_a = 1,55 А', 'Выходная характеристика, I_a = 1,55 А', 'char_155.png')

# plot_char(data_165['I'], data_165['f'], 'tab:brown',
#           'I_a = 1,65 А', 'Выходная характеристика, I_a = 1,65 А', 'char_165.png')

# Гистерезисная петля 1,15 А
plt.figure(figsize=(10, 7))
Xu, Yu = build_curve_smooth(data_1151['I'], data_1151['f'])
Xd, Yd = build_curve_smooth(data_1152['I'], data_1152['f'])
plt.plot(Xu, Yu, 'tab:blue', linewidth=2.5, label='Нарастание', zorder=2)
plt.plot(Xd, Yd, 'tab:red', linewidth=2.5, label='Убывание', zorder=2)
plt.scatter(data_1151['I'], data_1151['f'], color='tab:blue', s=40, zorder=5, edgecolors='black', linewidths=0.5)
plt.scatter(data_1152['I'], data_1152['f'], color='tab:red', s=40, zorder=5, edgecolors='black', linewidths=0.5)
plt.axhline(0, color='gray', linewidth=0.8, linestyle='--', alpha=0.7)
plt.axvline(0, color='gray', linewidth=0.8, linestyle='--', alpha=0.7)
plt.xlabel('Ток в катушках НЭ, А', fontsize=13)
plt.ylabel('Частота биений, Гц', fontsize=13)
plt.title('Гистерезис выходной характеристики, I_a = 1,15 А', fontsize=14, fontweight='bold')
plt.legend(fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('char_115_hysteresis.png', dpi=150, bbox_inches='tight')
plt.show()

# ========== ВЫЧИСЛЕНИЯ ==========
def find_transfer_coefficient(I, f, min_abs_I=10):
    I, f = np.array(I, float), np.array(f, float)
    m = np.abs(I) > min_abs_I
    if m.sum() < 2:
        return None
    return np.polyfit(I[m], f[m], 1)[0]

def find_lock_in_zone(I, f, threshold=50):
    I, f = np.array(I, float), np.array(f, float)
    m = np.abs(f) < threshold
    if not m.any():
        return None, None, None
    return I[m].max() - I[m].min(), I[m].min(), I[m].max()

datasets = [
    ('1.15 А', data_115), ('1.15 А (ортог.)', data_115_orth),
    ('1.25 А', data_125), ('1.35 А', data_135),
    ('1.45 А', data_145), ('1.55 А', data_155), ('1.65 А', data_165),
]

print('=' * 70)
print('РЕЗУЛЬТАТЫ ОБРАБОТКИ ДАННЫХ')
print('=' * 70)
K_main = []
widths_Hz = []
Ia_vals = []
for name, d in datasets:
    K = find_transfer_coefficient(d['I'], d['f'])
    w, lo, hi = find_lock_in_zone(d['I'], d['f'])
    wHz = w * abs(K) if (w and K) else None
    print(f'\n{name}:')
    print(f'  K = {K:.2f} Гц/А')
    if w is not None:
        print(f'  Зона захвата: ΔI = {w:.2f} А ({lo:.2f} … {hi:.2f}) → Δν = {wHz:.0f} Гц')
    if 'ортог' not in name:
        K_main.append(K)
        if wHz:
            widths_Hz.append(wHz)
            Ia_vals.append(float(name.split()[0]))

print(f'\nСредний K (основная мода): {np.mean(K_main):.2f} Гц/А')

# Зависимость ширины зоны захвата от тока накачки
plt.figure(figsize=(10, 7))
plt.plot(Ia_vals, widths_Hz, 'bo-', linewidth=2.5, markersize=10)
for Ia, w in zip(Ia_vals, widths_Hz):
    plt.annotate(f'{w:.0f}', (Ia, w), textcoords='offset points', xytext=(0, 10), ha='center', fontsize=11)
plt.xlabel('Ток накачки I_a, А', fontsize=13)
plt.ylabel('Ширина зоны захвата Δν, Гц', fontsize=13)
plt.title('Зависимость ширины зоны захвата от тока накачки', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('lock_in_zone_vs_Ia.png', dpi=150, bbox_inches='tight')
plt.show()