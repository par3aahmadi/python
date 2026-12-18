def aval_ast(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


def filter_aval(adadha):
    natije = []
    for n in adadha:
        if aval_ast(n):
            natije.append(n)
    return natije


adadha = [2, 3, 4, 5, 8, 11, 13, 15, 17]
print("Adadha-ye aval:", filter_aval(adadha))

mahsoolat = [
    {"esm": "Laptap", "gheymat": 25000000},
    {"esm": "Maus", "gheymat": 500000},
    {"esm": "Kibord", "gheymat": 1200000},
    {"esm": "Monitor", "gheymat": 7000000},
]

mahsoolat.sort(key=lambda item: item["gheymat"])

for p in mahsoolat:
    print(p["esm"], p["gheymat"])
