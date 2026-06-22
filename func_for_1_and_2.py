'''
Задание 1.

Функция для подсчета суммы цифр числа
'''

def sum_of_digits(n):
    if n < 10:
        return n
    return n % 10 + sum_of_digits(n // 10)


'''
Задание 2.

Функция для вывода инверсий
и расчёта их кол-ва
'''

def print_and_count_inversions(left, i, right_j):
    for k in range(i, len(left)):
        print(f"({left[k]}, {right_j})")
    return len(left) - i # кол-во оставшихся элементов в left, которые больше right_j - общее кол-во инверсий для текущего шага