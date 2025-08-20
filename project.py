import time

# طباعة رسالة ترحيب مع خطوط
print("⌛ Welcome to the Pomodoro Timer!")
print("---------------------------------")
print("---------------------------------")

# التحقق من صحة إدخال المستخدم
while True:
    try:
        minutes = int(input("Enter the time in minutes: "))
        if minutes <= 0:
            print("❌ Please enter a positive number greater than 0.")
            continue
        break
    except ValueError:
        print("❌ Invalid input! Please enter an integer number.")

print("-----------------------------")
print("⏳ Timer started! Stay focused!")
print("-----------------------------")

# تحويل الدقائق إلى ثواني
total_sec = minutes * 60

# بدء العد التنازلي
while total_sec >= 0:  # نغير الشرط لتشمل الصفر
    min_left = total_sec // 60
    sec_left = total_sec % 60
    print(f"\rTime left: {min_left:02d}:{sec_left:02d}", end="")
    time.sleep(1)
    total_sec -= 1

# انتهاء العد
print("\n-----------------------------")
print("✅ Time's up! Take a break!")
print("-----------------------------")
