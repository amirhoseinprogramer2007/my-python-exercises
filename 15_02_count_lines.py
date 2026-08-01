try:
    with open("students.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()
        print("تعداد خطوط:", len(lines))
except FileNotFoundError:
    print("فایل وجود ندارد.")