class Sutemeny:
    def __init__(self, nev: str, tipus: str, ar: int):
       self.nev = nev
       self.tipus = tipus
       self.ar = ar
    
sutemenyek = []

with open("cuki.txt","r",encoding="utf-8") as fajl:
    for sor in fajl:
        darabol = sor.split(';')
        egySuti = Sutemeny(darabol[0],darabol[1],int(darabol[2]))
        sutemenyek.append(egySuti)

print(f"d) feladat:\n\tA cuki.txt-ben összesen {len(sutemenyek)} sütemény található")

vegyesOsszes = 0
for suti in sutemenyek:
    if suti.tipus == "vegyes":
        vegyesOsszes += suti.ar
print(f"e) feladat:\n\tA vegyes süteméynek ára összesen {vegyesOsszes} Ft")


with open("akciosTortak.txt","w",encoding="utf-8") as fajl:
    for suti in sutemenyek:
        if  suti.ar<10000 and suti.tipus == "torta":
            fajl.write(f"{suti.nev}; {round(suti.ar*0.9)}\n")
print("f) feladat: fájlbaírás")
