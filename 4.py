filmha = []

while True:
    print()
    print("1. Namayesh filmha")
    print("2. Ezafe kardan film")
    print("3. Hazf kardan film")
    print("4. Moratab sazi")
    print("5. Khorooj")

    entekhab = input("Entekhab konid: ")

    if entekhab == "1":
        if len(filmha) == 0:
            print("List khali ast")
        else:
            i = 1
            for film in filmha:
                print(i, film[0], film[1], film[2])
                i = i + 1

    elif entekhab == "2":
        esm = input("Esm-e film: ")
        sal = int(input("Sal-e enteshar: "))
        emtiyaz = float(input("Emtiyaz: "))
        filmha.append((esm, sal, emtiyaz))
        print("Film ezafe shod")

    elif entekhab == "3":
        esm = input("Esm-e film: ")
        peyda_shod = False
        for film in filmha:
            if film[0] == esm:
                filmha.remove(film)
                peyda_shod = True
                break
        if peyda_shod:
            print("Film hazf shod")
        else:
            print("Film peyda nashod")

    elif entekhab == "4":
        filmha.sort()
        print("Filmha moratab shodand")

    elif entekhab == "5":
        break

    else:
        print("Entekhab eshtebah ast")
