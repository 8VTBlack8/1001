def count_unique_numbers():
    N = int(input("Введите кол-во чиселЖ"))
    numbers = list(map(int, input("Введите числа через пробелЖ").split()))
    if len(numbers) != N:
        print("Количество введенных чисел не соответствует заданному!")
        return
    unique_numbers = set(numbers)
    print(len(unique_numbers))

if __name__ == '__main__':
    count_unique_numbers()