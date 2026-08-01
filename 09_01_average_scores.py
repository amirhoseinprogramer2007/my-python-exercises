scores = []
n = int(input("تعداد نمرات را وارد کنید: "))
for i in range(n):
    score = float(input(f"نمره {i+1}: "))
    scores.append(score)
average = sum(scores) / len(scores)
print("میانگین نمرات:", average)