def sum(a, b):
     return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "Không thể chia cho 0"
    return a / b
a = float(input("Nhập số a: "))
b = float(input("Nhập số b: "))
while True:
    n = int(input("Chọn phép tính (1: Cộng, 2: Trừ, 3: Nhân, 4: Chia): "))
    if n < 1 or n > 4:
        print("không tồn tại phép tính")
    else:
        break
if n == 1:
    print("Kết quả:", sum(a, b))
elif n == 2:
    print("Kết quả:", subtract(a, b))
elif n == 3:
    print("Kết quả:", multiply(a, b))
elif n == 4:
    print("Kết quả:", divide(a, b))
