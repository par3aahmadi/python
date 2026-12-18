daramad = float(input("Daramad ra vared konid: "))

if daramad <= 10000000:
    maliyat = 0
elif daramad <= 25000000:
    maliyat = (daramad - 10000000) * 10 / 100
else:
    maliyat = (25000000 - 10000000) * 10 / 100
    maliyat = maliyat + (daramad - 25000000) * 20 / 100

pasokh = input("Aya karmand farzand darad? (bale/na): ")

if pasokh == "bale":
    maliyat = maliyat - 500000
    if maliyat < 0:
        maliyat = 0

print("Maliyat nahayi:", maliyat)
