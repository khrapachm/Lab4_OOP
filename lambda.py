numbers = [42, 15, 8, 23, 4, 16]
print(f"Масив до сортування: {numbers}")

sort_delegate = lambda array: array.sort()

sort_delegate(numbers)

print(f"Масив після сортування: {numbers}\n")
print("-" * 30 + "\n")