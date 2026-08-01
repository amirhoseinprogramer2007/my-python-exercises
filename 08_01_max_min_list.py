numbers = []
for i in range(5):
    num = float(input(f"عدد {i+1} را وارد کنید: "))
    numbers.append(num)
print("بزرگ‌ترین:", max(numbers))
print("کوچک‌ترین:", min(numbers))