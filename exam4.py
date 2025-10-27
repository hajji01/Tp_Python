def plus_one(digits: list[int]) -> list[int]:
    carry = 1
    for i in range(len(digits) - 1, -1, -1):
        s = digits[i] + carry
        digits[i] = s % 10
        carry = s // 10
        if carry == 0:
            break
    if carry:
        digits.insert(0, carry)
    return digits

print(plus_one([1,2,3]))  
print(plus_one([4,3,2,1]))
print(plus_one([9]))     