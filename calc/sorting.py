from calc.arrays import MIN_VALUE, MAX_VALUE

METHODS={}

def not_in_order(a, b, descending):
    #True, если пара (a, b) нарушает требуемый порядок
    if descending:
        return a < b
    return a > b

def ranshe(a, b, descending):
    if descending:
        return a > b
    return a < b
    
def bubble(array, descending=False):
    #Сортировка пузырьком (in place, возвращает None)
    n = len(array)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            # если пара не по порядку — меняем местами
            if not_in_order(array[j], array[j + 1], descending):
                array[j], array[j + 1] = array[j + 1], array[j]
                swapped = True
        if not swapped:
            break


def selection(array, descending=False):
    #Сортировка выбором (in place, возвращает None)
    n = len(array)
    for i in range(n - 1):
        best = i
        for j in range(i + 1, n):
            if not_in_order(array[best], array[j], descending):
                best = j
        array[i], array[best] = array[best], array[i]


def insertion(array, descending=False):
    #Сортировка вставками (in place, возвращает None).
    n = len(array)
    for i in range(1, n):
        current = array[i]
        j = i
        while j > 0 and not_in_order(array[j - 1], current, descending):
            array[j] = array[j - 1]
            j -= 1
        array[j] = current


def counting(array, descending=False):
    #Сортировка подсчётом (in place, возвращает None)
    size = MAX_VALUE - MIN_VALUE + 1
    counters = [0] * size
    for value in array:
        counters[value - MIN_VALUE] += 1
    k = 0
    # при descending обходим счётчики в обратном порядке
    indices = range(size)
    if descending:
        indices = range(size - 1, -1, -1)
    for index in indices:
        for _ in range(counters[index]):
            array[k] = index + MIN_VALUE
            k += 1

def to_organize(array, left, right, descending):
    while left < right:
        opora = array[(left + right) // 2]
        i = left
        j = right
        while i <= j:
            while ranshe(array[i], opora, descending):
                i += 1
            while ranshe(opora, array[j], descending):
                j -= 1
            if i <= j:
                array[i], array[j] = array[j], array[i]
                i += 1
                j -= 1

        # Рекурсия только для меньшего участка ограничивает глубину стека.
        if j - left < right - i:
            to_organize(array, left, j, descending)
            left = i
        else:
            to_organize(array, i, right, descending)
            right = j

def quick(array, descending=False):
    to_organize(array, 0, len(array) - 1, descending)


def merge(array, descending=False):
    merge_sort(array, 0, len(array) - 1, descending)


def merge_sort(array, left, right, descending):
    if left >= right:
        return

    middle = (left + right) // 2

    merge_sort(array, left, middle, descending)
    merge_sort(array, middle + 1, right, descending)

    merge_parts(array, left, middle, right, descending)

def merge_parts(array, left, middle, right, descending):
    result = []
    i = left
    j = middle + 1
    while i <= middle and j <= right:
        if ranshe(array[j], array[i], descending):
            result.append(array[j])
            j += 1
        else:
            result.append(array[i])
            i += 1
    result.extend(array[i:middle + 1])
    result.extend(array[j:right + 1])
    array[left:right + 1] = result

def proseyat(array, i, size, descending):
    while True:
        selected = i
        for c in [2 * i + 1, 2 * i + 2]:
            if c < size:
                if not_in_order(array[c], array[selected], descending):
                    selected = c
        if selected == i:
            return
        array[i], array[selected] = array[selected], array[i]
        i = selected


def heap(array, descending=False):
    n = len(array)
    for i in range(n // 2 - 1, -1, -1):
        proseyat(array, i, n, descending)
    for end in range(n - 1, 0, -1):
        array[0], array[end] = array[end], array[0]
        proseyat(array, 0, end, descending)

METHODS['bubble'] = bubble
METHODS['selection'] = selection
METHODS['insertion'] = insertion
METHODS['counting'] = counting
METHODS['quick'] = quick
METHODS['merge'] = merge
METHODS['heap'] = heap
