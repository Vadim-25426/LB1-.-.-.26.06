import argparse
from calc.arrays import MAX_VALUE, MIN_VALUE
from calc.sorting import METHODS

def build_razb():
    parser = argparse.ArgumentParser(prog='mathtool',allow_abbrev=False,description='Инструмент для математических вычислений')
    subparsers = parser.add_subparsers(dest='command', help='Доступные команды')

    #solve
    sol_p = subparsers.add_parser('solve', allow_abbrev=False, help='Решение уравнения')
    sol_p.add_argument('-a', type=int, help='Коэффициент A')
    sol_p.add_argument('-b', type=int, help='Коэффициент B')
    sol_p.add_argument('-c', type=int, help='Коэффициент C')

    #stats
    stats_p = subparsers.add_parser('stats', allow_abbrev=False, help='Показатели последовательности')
    stats_p.add_argument('--input', type=str, help='Файл с числами')

    #series
    ser = subparsers.add_parser('series', allow_abbrev=False, help='Сумма ряда')
    ser.add_argument('--func', required=True, help='Ряд: third, sqplus')
    gr = ser.add_mutually_exclusive_group(required=True)
    gr.add_argument('--terms', type=int, help='Количество слагаемых')
    gr.add_argument('--eps', type=float, help='Точность')

    #integrate
    int_p = subparsers.add_parser('integrate', allow_abbrev=False, help='Численное интегрирование')
    int_p.add_argument('--func', required=True, help='Функция: ratio, root')
    int_p.add_argument('--from', dest='start', type=float, required=True, help='Нижний предел')
    int_p.add_argument('--to', type=float, required=True, help='Верхний предел')
    int_p.add_argument('--steps', type=int, required=True, help='Количество шагов')

    # fill
    fill_p = subparsers.add_parser('fill', allow_abbrev=False, help='Генерация массива')
    fill_p.add_argument('-c', '--count', type=int, required=True, help='Количество элементов (от 1 до 1 000 000)')
    fill_p.add_argument('--min', type=int, default=MIN_VALUE, help='Минимальное значение')
    fill_p.add_argument('--max', type=int, default=MAX_VALUE, help='Максимальное значение')
    fill_p.add_argument('--seed', type=int, default=None, help='Начальное значение генератора')
    fill_p.add_argument('-o', '--output', type=str, default=None, help='Файл для сохранения')

    # sort
    sort_p = subparsers.add_parser('sort', allow_abbrev=False, help='Сортировка массива')
    sort_p.add_argument('-m', '--method', required=True, choices=METHODS.keys(), help='Метод сортировки')
    sort_p.add_argument('--order', choices=['asc', 'desc'], default='asc', help='Направление сортировки')
    sort_p.add_argument('-i', '--input', type=str, default=None, help='Файл с исходным массивом')
    sort_p.add_argument('-o', '--output', type=str, default=None, help='Файл для результата')

    # search
    search_p = subparsers.add_parser('search', allow_abbrev=False, help='Двоичный поиск')
    search_p.add_argument('-v', '--value', type=int, required=True, help='Искомое значение (модуль не больше 1000)')
    search_p.add_argument('-i', '--input', type=str, default=None, help='Файл с массивом по возрастанию')

    return parser





