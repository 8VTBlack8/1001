def minimum_boats():
    m = int(input("Введите максимальный вес лодки:"))
    n = int(input("Введите кол-во рыбаков:"))
    weights = []
    for _in range(n):
        weight = int(input("Введите вес рыбака:"))
        weights.append(weight)
        weights.sort()
        left = 0
        rigth = n-1
        while left <= rigth:

        if weights[left] + weights[right] <= m:
            left += 1
            rigth -= 1
            boats_count += 1

            print(boats_count)

    if __name__ == "__main__":
        minimum_boats()