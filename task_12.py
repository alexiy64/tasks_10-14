
import numpy as np
import matplotlib.pyplot as plt

# 1)

x = np.linspace(-2 * np.pi, 2 * np.pi, 500)

y1 = np.sin(x)
y2 = np.cos(x)

plt.figure(figsize=(10, 5))

plt.plot(x, y1, label='sin(x)')
plt.plot(x, y2, label='cos(x)')

plt.title('sin(x) и cos(x)')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True)

# 2)
plt.savefig('functions.png')

plt.show()


# 3)

x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)

X, Y = np.meshgrid(x, y)


# 4)


x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)

x = x[x != 0]# Исключаем нули, чтобы избежать деления на ноль
y = y[y != 0]

X, Y = np.meshgrid(x, y)

Z = 1 / X**2 + 1 / Y**2

# Трёхмерный график
fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z, cmap='viridis')

ax.set_title('Поверхность g(x,y)')
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('g(x,y)')

plt.show()
                                                                                                                                                                                                                                  
# Контурный график
plt.figure(figsize=(8, 6))

contour = plt.contourf(X, Y, Z, levels=30, cmap='plasma')
plt.colorbar(contour, label='g(x,y)')

plt.title('Контурный график g(x,y)')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)

plt.show()

# Точечный трёхмерный график
fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')

ax.scatter(X, Y, Z, c=Z, cmap='viridis', s=10)

ax.set_title('Точечный график g(x,y)')
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('g(x,y)')

plt.show()
