text = input("یک رشته وارد کنید: ")
if len(text) >= 3:
    first_three = text[:3]
    last_three = text[-3:]
    print("سه حرف اول:", first_three)
    print("سه حرف آخر:", last_three)
else:
    print("رشته کوتاه‌تر از ۳ کاراکتر است.")