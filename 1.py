numbers = []

while True:
    s = input("Nhập số (Enter để dừng): ")
    if s == "":
        break
    numbers.append(int(s))   # chuyển sang số nguyên

numbers.sort(reverse=True)

print("5 số lớn nhất là:")
print(numbers[:5])