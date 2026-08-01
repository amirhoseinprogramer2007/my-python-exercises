students = {}
n = int(input("تعداد دانش‌آموزان: "))
for i in range(n):
    name = input(f"اسم دانش‌آموز {i+1}: ")
    score = float(input(f"نمره {name}: "))
    students[name] = score
print("دیکشنری نهایی:", students)