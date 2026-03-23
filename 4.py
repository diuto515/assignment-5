def tinh_tong(lst):
    total = 0
    for x in lst:
        total = total + x
    return total

# chạy thử
nums = [1, 2, 3, 4, 5]
print("Tổng là:", tinh_tong(nums))