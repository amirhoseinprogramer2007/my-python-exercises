def bubble_sort(lst):
    n = len(lst)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lst[j] > lst[j + 1]:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]
    return lst
my_list = list(map(int, input("اعداد را با فاصله وارد کنید: ").split()))
sorted_list = bubble_sort(my_list.copy())
print("لیست مرتب شده:", sorted_list)