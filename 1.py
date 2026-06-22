from func_for_1_and_2 import print_and_count_inversions


def merge(left, right):
    result = []
    i = j = 0
    count_inversions = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            count_inversions += print_and_count_inversions(left, i, right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result, count_inversions


def merge_sort(arr):
    if len(arr) <= 1:
        return arr, 0

    mid = len(arr) // 2

    left, left_inversions = merge_sort(arr[:mid])
    right, right_inversions = merge_sort(arr[mid:])
    merged, merge_inversions = merge(left, right)

    total_inversions = left_inversions + right_inversions + merge_inversions

    return merged, total_inversions


print("Задание 2.")

arr = [2, 4, 1, 3, 5]
sorted_arr, total_inversions = merge_sort(arr)
print(f"\nОтсортированный массив: {sorted_arr}")
print(f"Общее кол-во инверсий: {total_inversions}")