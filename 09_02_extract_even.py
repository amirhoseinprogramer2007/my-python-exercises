numbers = list(map(int, input("اعداد را با فاصله وارد کنید: ").split()))
even_numbers = []
for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)
print("اعداد زوج:", even_numbers)