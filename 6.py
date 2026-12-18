import datetime


def ezafe_daneshjo():
    esm = input("Esm: ")
    nomre = float(input("Nomre: "))

    f = open("grades.csv", "a")
    f.write(esm + "," + str(nomre) + "\n")
    f.close()

    print("Daneshjo zakhire shod")


def gereftan_miangin():
    try:
        f = open("grades.csv", "r")
    except FileNotFoundError:
        print("File grades.csv peyda nashod")
        return None

    majmo = 0
    tedad = 0

    for khat in f:
        bakhshha = khat.strip().split(",")
        if len(bakhshha) == 2:
            majmo = majmo + float(bakhshha[1])
            tedad = tedad + 1

    f.close()

    if tedad == 0:
        print("Hich nomre-i vojud nadarad")
        return None

    return majmo / tedad


def neveshtan_gozaresh(miangin):
    emrooz = str(datetime.date.today())

    f = open("report.txt", "w")
    f.write("Tarikh: " + emrooz + "\n")
    f.write("Miangin: " + str(round(miangin, 2)) + "\n")
    f.close()

    print("Gozaresh zakhire shod")


while True:
    print()
    print("1. Ezafe kardan daneshjo")
    print("2. Namayesh miangin")
    print("3. Neveshtan gozaresh")
    print("4. Khorooj")

    entekhab = input("Entekhab konid: ")

    if entekhab == "1":
        ezafe_daneshjo()
    elif entekhab == "2":
        miangin = gereftan_miangin()
        if miangin is not None:
            print("Miangin:", round(miangin, 2))
    elif entekhab == "3":
        miangin = gereftan_miangin()
        if miangin is not None:
            neveshtan_gozaresh(miangin)
    elif entekhab == "4":
        break
    else:
        print("Entekhab eshtebah ast")
