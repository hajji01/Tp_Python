def count_even_odd(numbers: tuple[int, ...]) -> tuple[int, int]:
    even = sum(1 for n in numbers if n % 2 == 0)
    odd = len(numbers) - even
    return even, odd

numbers = (1,2,3,4,5,6,7,8,9)
even, odd = count_even_odd(numbers)
print("Nombre de nombres pairs :", even)
print("Nombre de nombres impairs :", odd)
