word = input("یک کلمه وارد کنید: ")
if word == word[::-1]:
    print("پالیندروم است")
else:
    print("پالیندروم نیست")