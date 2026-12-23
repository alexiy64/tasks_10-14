import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# 1
print(1)
x, n = sp.symbols('x n')

# а)
a = sp.limit(sp.cos(sp.sqrt(x))**(1/x), x, 0, dir='+')
print('а)', a)

# б)
b = sp.limit(sp.cos(x / sp.sqrt(n))**n, n, sp.oo)
print('б)', b)


# 2
print('\n2')
x = sp.symbols('x')
f = x**2 * sp.sin(3*x) * sp.exp(-x)

df = sp.diff(f, x)
print('\nПроизводная:', df.simplify())
print('Значение в точке pi/4:', df.subs(x, sp.pi/4).simplify())


# 3
print('\n3')
f = x / sp.sqrt(x**2 + 1)

integral = sp.integrate(f, x)
integral_2 = sp.integrate(f, (x, 0, 2))

print('\nНеопределённый интеграл:', integral)
print('Определённый интеграл:', integral_2)


# 4
print('\n4')
x, y, dy = sp.symbols('x y dy')

equation = 3*x**2 + 3*y**2*dy - 6*y - 6*x*dy
derivative = sp.solve(equation, dy)[0]

print('\nПроизводная неявной функции:', derivative)


# 5
print('\n5')
f = sp.Piecewise((x**2, x < 0), (sp.sin(x), x >= 0))

df = sp.diff(f, x)

print('\nПроизводная:', df)
print('Левая производная в точке 0:', sp.limit(2*x, x, 0, dir='-'))
print('Правая производная в точке 0:', sp.limit(sp.cos(x), x, 0, dir='+'))


# 6
print('\n6')
x, y = sp.symbols('x y')
f = x + y

integral = sp.integrate(f, (x, y, sp.sqrt(y)), (y, 0, 1))
print('\nДвойной интеграл:', integral)

x_values = np.linspace(0, 1, 200)

plt.figure(figsize=(8, 6))
plt.plot(x_values, x_values, label='y = x')
plt.plot(x_values, x_values**2, label='y = x^2')
plt.fill_between(x_values, x_values**2, x_values, alpha=0.3)

plt.xlabel('x')
plt.ylabel('y')
plt.title('Область интегрирования')
plt.legend()
plt.grid()
plt.show()

# 7
print('\n7')
x = sp.symbols('x')
expression = ((x**2 - 4)*(x + 3)) / (x**2 + x - 6)

result = sp.simplify(expression)
print('\nРезультат упрощения:', result)

# 8
print('\n8')
expression = sp.sin(x)**2 + sp.cos(x)**2 + sp.tan(x)**2 - sp.sec(x)**2

result = sp.trigsimp(expression)
print('\nРезультат:', result)


# 9
print('\n9')
x, y, z = sp.symbols('x y z', positive=True)

expression = 3*sp.log(x)*sp.log(y)/2 + 2*sp.log(z)
result = sp.logcombine(expression, force=True)

print('\nРезультат:', result)

# Проверка на трёх наборах чисел
values = [
    {x: 2, y: 4, z: 3},
    {x: 4, y: 2, z: 3},
    {x: 0.3, y: 0.4, z: 0.7}
]

for i, substitution in enumerate(values, start=1):
    original_value = sp.N(expression.subs(substitution))
    simplified_value = sp.N(result.subs(substitution))

    print(f'\nПроверка {i}:')
    print('Исходное выражение:', original_value)
    print('Упрощённое выражение:', simplified_value)


#10
print('\n10')
expression = (sp.sin(2*x) / (2*sp.sin(x)) + (sp.cos(2*x) - sp.cos(x)**2) / sp.sin(x)**2)

print('\nsimplify:', sp.simplify(expression))
print('trigsimp:', sp.trigsimp(expression))
