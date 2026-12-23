import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from scipy.interpolate import CubicSpline

# 1)

samples = stats.uniform.rvs(size=(10000, 30))

sums = np.sum(samples, axis=1)

mu = np.mean(sums)
sigma = np.std(sums, ddof=1)

print('Центральная предельная теорема:')
print('Выборочное среднее:', mu)
print('Выборочное стандартное отклонение:', sigma)

x_uniform = np.linspace(0, 1, 200)
y_uniform = stats.uniform.pdf(x_uniform)

plt.figure(figsize=(8, 5))
plt.plot(x_uniform, y_uniform, label='Равномерное распределение')
plt.title('Плотность равномерного распределения (0,1)')
plt.xlabel('x')
plt.ylabel('Плотность вероятности')
plt.legend()
plt.grid(True)
plt.show()

x_normal = np.linspace(0, 30, 500)
y_normal = stats.norm.pdf(x_normal, loc=mu, scale=sigma)

plt.figure(figsize=(8, 5))
plt.hist(sums, bins=40, density=True, alpha=0.6, label='Гистограмма сумм')

plt.plot(x_normal, y_normal, color='red', label='Нормальное распределение')

plt.title('Демонстрация центральной предельной теоремы')
plt.xlabel('Сумма случайных величин')
plt.ylabel('Плотность вероятности')
plt.legend()
plt.grid(True)
plt.show()


# 2)

t = np.array([0, 1, 2, 3, 4, 5])

x = np.array([0, 1, 2.5, 4, 6, 8])
y = np.array([0, 2, 1, 3, 2, 4])

spline = CubicSpline(x, y)

x_new = np.linspace(x.min(), x.max(), 300)

y_new = spline(x_new)

dx = np.diff(x)
dy = np.diff(y)

distance_original = np.sum(np.sqrt(dx**2 + dy**2))

dx_new = np.diff(x_new)
dy_new = np.diff(y_new)

distance_spline = np.sum(np.sqrt(dx_new**2 + dy_new**2))

print('\nИнтерполяция:')
print('Длина по исходным точкам:', distance_original)
print('Длина по сплайну:', distance_spline)

plt.figure(figsize=(9, 6))

plt.plot(x_new, y_new, color='blue', label='Кубический сплайн')

plt.scatter(x, y, color='red', s=50, label='Исходные точки')

plt.title('Интерполяция кубическими сплайнами')
plt.xlabel('Координата x')
plt.ylabel('Координата y')
plt.legend()
plt.grid(True)

plt.show()
