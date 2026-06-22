from func_for_1_and_2 import sum_of_digits


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if sum_of_digits(left[i]) <= sum_of_digits(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


print("Задание 1.")

arr = [105, 22, 1001, 45, 12]
print(f"Сортировка по сумме цифр: {merge_sort(arr)}")