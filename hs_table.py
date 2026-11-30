# хэш таблица
# вставка O(n)
# поиск O(n)
# удаление O(n)

class hs_table:

    def __init__(self, rang):
        self.set_rang(rang)
        self.table = []
        self.emptines = 0
        for i in range(self.rang):
            self.table.append([])
        print(self.table)

    def set_rang(self, rang):
        if rang < 0:
            raise ValueError("Возраст не может быть отрицательным")
        self.rang = rang

    def append_table(self, key, vallue):

        if self.emptines == self.rang:
            for i in range(self.rang):
                self.table.append([])
            self.rang *= 2

        h = hash(key) % (self.rang-1)
        key_vallue = key, vallue

        while self.table[h] != []:
            print(h)
            h += 1
            if h == self.rang:
                h = -1

        self.table[h] = tuple(key_vallue)
        print(self.table)
        self.emptines += 1

    def find_table(self, find_key):
        h = hash(find_key) % (self.rang-1)
        while True:
            if find_key == self.table[h][0]:
                return self.table[h][1]
                break
            else:
                h += 1

    def delete_table(self, find_key):
        h = hash(find_key) % (self.rang-1)
        while True:
            if find_key == self.table[h][0]:
                self.table[h] = []
                return self.table[h]
                break
            else:
                h += 1
