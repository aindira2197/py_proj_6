
soz = input("So‘z kiriting: ")

soz = soz.lower()

teskari = soz[::-1]

if soz == teskari:
    print("Bu so‘z palindrom")
else:
    print("Bu so‘z palindrom emas")
