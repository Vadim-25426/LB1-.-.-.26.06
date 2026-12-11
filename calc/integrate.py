import math
from calc.equation import solve
diap = 100000
def prov(a, b, steps):
    if not (math.isfinite(a) and math.isfinite(b)):
        raise ValueError('Границы интегрирования должны быть конечными числами; код 1')
    if b <= a:
        raise ValueError('Начальный предел не меньше конечного; код 1')
    if not (1 <= steps <= 100000):
        raise ValueError(f'Количество шагов должно быть в диапазоне до {diap}; код 1')


def F_ratio(x):
    return x / (x+1)

def F_root(x):
    return math.sqrt(x**2+1)

def F_rg(x):
    return -x**2 + 2*x + 5
x=solve(-1,2,5)[2]
FUNCTIONS={
    'ratio':(F_ratio, 'F(x) = x / (x+1)', 0, 20, True),
    'root':(F_root, 'F(x) = sqrt(x^2 + 1)', -5, 5, False)
}

def integral(f_name, a, b, steps):
    if f_name not in FUNCTIONS:
        raise ValueError('Неизвестная функция; код 1')
    F, formula, low, high, granits = FUNCTIONS[f_name]
    if granits:
        if not(low <= a and b <= high):
            raise ValueError('предел вне промежутка')
    else:
        if not(low < a and b < high):
                raise ValueError('предел вне промежутка')
    prov(a, b, steps)
    dx = (b - a) / steps
    res=0
    for i in range(steps):
        x = a + i * dx
        res += F(x) * dx
    return f'Значение интеграла:{res:.4f}'
