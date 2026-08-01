a = float(input("عدد اول: "))
b = float(input("عدد دوم: "))
c = float(input("عدد سوم: "))
if a >= b and a >= c:
    max_num = a
elif b >= a and b >= c:
    max_num = b
else:
    max_num = c
print("بزرگ‌ترین:", max_num)