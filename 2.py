n = int(input("Nhập số: "))

is_prime = True

if n < 2:
    is_prime = False
else:
    for i in range(2, n):
        if n % i == 0:
            is_prime = False
            break

if is_prime:
    print("Là số nguyên tố")
else:
    print("Không phải số nguyên tố")