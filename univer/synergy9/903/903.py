def check_numbers():
    numbers = input("Введите последовательность чисел через пробел: ").split()
    seen_numbers = set()
    for number in numbers:
        if number in seen_numbers:
            print("YES")
        else:
            print("NO")
            seen_numbers.add(number)

if __name__ == "__main__":
    check_numbers()