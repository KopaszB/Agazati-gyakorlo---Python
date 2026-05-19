szam = int(input('Kérek egy egyjegyű pozitív számot (0-9): '))
while szam<0 or szam>9:
    szam = int(input('Kérek egy egyjegyű pozitív számot (0-9): '))
else:
    print("Az ellenőrzött bekérés sikeres!")

if szam%2==0:
    print(f"A bekért szám ({szam}) páros.")
else:
    print(f"A bekért szám ({szam}) páratlan.")