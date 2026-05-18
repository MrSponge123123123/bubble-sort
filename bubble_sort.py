def bubble_sort(l: list) -> list:
    while True:
        c = 0
        for i in range(len(l) - 1):
            if l[i] > l[i + 1]:
                l[i], l[i + 1] = l[i + 1], l[i]
                c += 1

        if c == 0:
            break

    return l