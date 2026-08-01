correct_password = "1234"
user_input = input("رمز عبور را وارد کنید: ")
while user_input != correct_password:
    print("رمز اشتباه است، دوباره تلاش کنید.")
    user_input = input("رمز عبور را وارد کنید: ")
print("ورود موفقیت‌آمیز!")