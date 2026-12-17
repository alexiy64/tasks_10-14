import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# 1)
x, n = sp.symbols('x n', real=True)

# а) lim(x -> 0+) (cos(sqrt(x)))^(1/x)
limit_a = sp.limit(
    sp.cos(sp.sqrt(x))**(1/x),
    x, 0, dir='+'
)

print('1а) Первый предел:', limit_a)


# б) lim(n -> infinity) cos^n(x / sqrt(n))
limit_b = sp.limit(
    sp.cos(x / sp.sqrt(n))**n,
    n, sp.oo
)

print('1б) Второй предел:', limit_b)

# 2)

x = sp.symbols('x')

f = x**2 * sp.sin(3*x) * sp.exp(-x)

f_derivative = sp.simplify(sp.diff(f, x))

value = f_derivative.subs(x, sp.pi/4)

print('\n2. Производная:', f_derivative)
print('Значение производной в точке pi/4:', sp.simplify(value))

# 3)

f = x / sp.sqrt(x**2 + 1)

# Неопределённый интеграл
integral = sp.integrate(f, x)

# Определённый интеграл от 0 до 2
definite_integral = sp.integrate(f, (x, 0, 2))

print('\n3. Неопределённый интеграл:', integral)
print('Определённый интеграл:', definite_integral)

# 4)

x, y, dy = sp.symbols('x y dy')

# Дифференцированное уравнение:
# 3*x**2 + 3*y**2*y' = 6*y + 6*x*y'

equation = sp.Eq(
    3*x**2 + 3*y**2*dy,
    6*y + 6*x*dy
)

derivative = sp.solve(equation, dy)[0]

print('\n4. Производная неявной функции:', derivative)

# 5)

x = sp.symbols('x')

f = sp.Piecewise(
    (x**2, x < 0),
    (sp.sin(x), x >= 0)
)

derivative = sp.diff(f, x)

print('\n5. Производная кусочной функции:', derivative)

# Проверка производных слева и справа в точке 0
left_derivative = sp.limit(2*x, x, 0, dir='-')
right_derivative = sp.limit(sp.cos(x), x, 0, dir='+')

print('Левая производная в точке 0:', left_derivative)
print('Правая производная в точке 0:', right_derivative)

# 6)

x, y = sp.symbols('x y')

f = x + y

# Область: 0 <= x <= 1  x**2 <= y <= x
# Порядок интегрирования dx dy: 0 <= y <= 1  y <= x <= sqrt(y)

integral = sp.integrate(
    f,
    (x, y, sp.sqrt(y)),
    (y, 0, 1)
)

print('\n6. Двойной интеграл:', integral)

# Построение области интегрирования
x_values = np.linspace(0, 1, 200)

plt.figure(figsize=(8, 6))

plt.plot(x_values, x_values, label='y = x')
plt.plot(x_values, x_values**2, label='y = x^2')

plt.fill_between(
    x_values,
    x_values**2,
    x_values,
    alpha=0.3
)

plt.xlabel('x')
plt.ylabel('y')
plt.title('Область интегрирования D')
plt.legend()
plt.grid(True)
plt.show()


# 7)

x = sp.symbols('x')

expression = ((x**2 - 4)*(x + 3)) / (x**2 + x - 6)

result = sp.simplify(expression)

print('\n7. Упрощённое выражение:', result)


# 8)

x = sp.symbols('x')

expression = (
    sp.sin(x)**2
    + sp.cos(x)**2
    + sp.tan(x)**2
    - sp.sec(x)**2
)

result = sp.trigsimp(expression)

print('\n8. Результат trigsimp:', result)


# 9)

x, y, z = sp.symbols('x y z', positive=True)

expression = (
    sp.Rational(3, 2) * sp.log(x) * sp.log(y)
    + 2 * sp.log(z)
)

result = sp.logcombine(expression, force=True)

print('\n9. Результат logcombine:', result)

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


# 10)

x = sp.symbols('x')

expression = (
    sp.sin(2*x) / (2*sp.sin(x))
    + (sp.cos(2*x) - sp.cos(x)**2) / sp.sin(x)**2
)

result_simplify = sp.simplify(expression)
result_trigsimp = sp.trigsimp(expression)

print('\n10. Результат simplify:', result_simplify)
print('10. Результат trigsimp:', result_trigsimp)

aAtext = text.replace("А", "О")
print(aAtext)
