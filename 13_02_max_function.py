def max_of_two(a, b):
    if a > b:
        return a
    else:
        return b
x = float(input("عدد اول: "))
y = float(input("عدد دوم: "))
print("بزرگ‌تر:", max_of_two(x, y))