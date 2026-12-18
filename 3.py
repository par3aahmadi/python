adad = int(input("Adad ra vared konid: "))

if adad < 2:
    print(adad, "adad aval nist")
else:
    for i in range(2, adad):
        if adad % i == 0:
            print(adad, "adad aval nist")
            break
    else:
        print(adad, "adad aval ast")
