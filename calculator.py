def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "錯誤：除數不能為零"
    return a / b


print("Calculator v1.1.1")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("請選擇功能：")

a = float(input("輸入第一個數字："))
b = float(input("輸入第二個數字："))

if choice == "1":
    print("結果：", add(a, b))

elif choice == "2":
    print("結果：", subtract(a, b))

elif choice == "3":
    print("結果：", multiply(a, b))

elif choice == "4":
    print("結果：", divide(a, b))

else:
    print("無效的選項")