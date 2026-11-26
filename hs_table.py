def locate(t, k):
    n = len(t)
    i = hash(k) % n
    free = None

    for _ in range(n):
        c = t[i]
        if c is None:
            if free is None:
                free = i
        elif not c:
            if free is None:
                free = i
            break
        elif c[0][0] == k:
            return i, True

        i = (i + 1) % n

    return free, False


def expand_table(t):
    new = [[] for _ in range(len(t) * 2)]
    for c in t:
        if c:
            k, _ = c[0]
            i, _ = locate(new, k)
            new[i] = c
    t[:] = new


def append_table(t):
    k = input()
    v = input()
    i, _ = locate(t, k)
    if i is None:
        expand_table(t)
        i, _ = locate(t, k)
        print(f"Таблица расширена до {len(t)} ячеек.")

    t[i] = [(k, v)]
    print(t)


def find_table(t):
    k = input()
    i, found = locate(t, k)
    if found:
        print(t[i][0][1])
    else:
        print("Ключ не найден.")


def delete_table(t):
    k = input()
    i, found = locate(t, k)
    if found:
        t[i] = None
        print(t)
    else:
        print("Ключ не найден.")


if __name__ == "__main__":
    t = [[] for _ in range(8)]
    append_table(t)
    find_table(t)
    delete_table(t)
