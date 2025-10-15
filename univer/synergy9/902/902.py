def count_common_numbers():
    N1 = int(input("Введите кол-во чисел в первом списке: "))
    list1 = set()
    for _ in range(N1):
        number = int(input())
        list1.add(number)

    N2 = int(input("Введите кол-во чисел во втором списке: "))
    commom_count = 0
    for _ in range(N2):
        number = int(input())
        if number not in list1:
            commom_count += 1
    print (commom_count)
if __name__ == '__main__':
    count_common_numbers()