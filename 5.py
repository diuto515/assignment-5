def bo_so_le(lst):
    result = []
    for x in lst:
        if x % 2 == 0:
            result.append(x)
    return result

# chạy thử
nums = [1, 2, 3, 4, 5, 6]
print("Ban đầu:", nums)
print("Sau khi bỏ số lẻ:", bo_so_le(nums))