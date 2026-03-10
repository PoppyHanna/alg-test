# Завдання 3 варіант 1



import random
import timeit

# --- Алгоритм сортування вставками ---
def insertion_sort(arr):
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

# --- Алгоритм сортування злиттям ---
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# --- Тестові дані ---
sizes = [1000, 5000, 10000]   # можна ще збільшувати
repeat = 3

def run_tests():
    for n in sizes:
        data = [random.randint(0, 100000) for _ in range(n)]
        print(f"\n=== Тест для n = {n} ===")

        # Вставки
        t_insert = timeit.timeit(lambda: insertion_sort(data), number=1)
        print(f"Insertion sort: {t_insert:.4f} c")

        # Злиття
        t_merge = timeit.timeit(lambda: merge_sort(data), number=1)
        print(f"Merge sort:    {t_merge:.4f} c")

        # Timsort (вбудований sorted)
        t_timsort = timeit.timeit(lambda: sorted(data), number=1)
        print(f"Timsort:       {t_timsort:.4f} c")

if __name__ == "__main__":
    run_tests()
