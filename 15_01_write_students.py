with open("students.txt", "w", encoding="utf-8") as file:
    for i in range(5):
        name = input(f"اسم دانش‌آموز {i+1}: ")
        file.write(name + "\n")
print("اسامی در فایل students.txt ذخیره شد.")