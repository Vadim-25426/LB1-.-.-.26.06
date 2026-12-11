import random
import sys
MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1000000
MAX_SEARCH = 1000

def validate_count(count):
    #Проверить количество элементов (1..MAX_COUNT)
    if not (1 <= count <= MAX_COUNT):
        raise ValueError(f'количество элементов вне диапазона от 1 до {MAX_COUNT}')


def validate_bounds(low, high):
    #Проверить границы значений и то, что low <= high
    if not (MIN_VALUE <= low <= MAX_VALUE) or  not (MIN_VALUE <= high <= MAX_VALUE):
        raise ValueError(f'границы значений вне диапазона от {MIN_VALUE} до {MAX_VALUE}')
    if low > high:
        raise ValueError('min должен быть не больше max')


def validate_values(values):
    #Проверить количество и диапазон всех значений массива
    validate_count(len(values))
    for v in values:
        if v < MIN_VALUE or v > MAX_VALUE:
            raise ValueError(f'значение {v} вне диапазона от {MIN_VALUE} до {MAX_VALUE}')

def is_ascending(array):
    #True, если массив упорядочен по неубыванию
    for i in range(len(array) - 1):
        if array[i] > array[i + 1]:
            return False
    return True


def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    #Сгенерировать список из count случайных целых в [low, high]
    random.seed(seed)
    result = []
    for _ in range(count):
        result.append(random.randint(low, high))
    return result


def binary_search(array, value):
    left = 0
    right = len(array) - 1
    while left <= right:
        middle = (left + right) // 2
        if array[middle] == value:
            return middle
        if array[middle] < value:
            left = middle + 1
        else:
            right = middle - 1
    return None

def read_array(path):
    #Прочитать массив из файла или с клавиатуры; проверить данные
    if path is not None:
        with open(path, encoding='utf-8-sig') as f:
            text = f.read()
    else:
        sys.stderr.write('Введите числа (пустая строка — конец ввода):\n')
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if not line.strip():
                break
            lines.append(line)
        text = ' '.join(lines)

    # запятые и пробельные символы — разделители
    text = text.replace(',', ' ')
    words = text.split()
    try:
        values = [int(w) for w in words]
    except ValueError:
        raise ValueError('некорректное целое число в массиве')

    validate_values(values)
    return values

def write_array(values, path):
    #Запись массива в файл или вывод на экран
    line = ' '.join(str(x) for x in values) + '\n'
    if path:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(line)
        print(f'Записано элементов: {len(values)} в файл {path}')
    else:
        print(line, end='')

