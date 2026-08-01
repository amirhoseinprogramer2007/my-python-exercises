names = []
for i in range(3):
    name = input(f"اسم {i+1} را وارد کنید: ")
    names.append(name)
if len(names) >= 3:
    print("اسم سوم:", names[2])
new_name = input("یک اسم جدید برای اضافه کردن وارد کنید: ")
names.append(new_name)
print("لیست نهایی:", names)