sentence = input("یک جمله وارد کنید: ")
count = 0
for char in sentence:
    if char != ' ':
        count += 1
print("تعداد حروف (بدون فاصله):", count)