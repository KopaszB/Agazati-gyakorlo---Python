def jotermes(szam):
    if szam>=5:
        return True
    else:
        return False

gyumolcsfak=["almafa","szilvafa","eperfa","körtefa","barackfa","cseresznyefa"]
gyumolcsfak.append("diófa")

import random
termesszam = 0
jotermoFa = 0
for fa in gyumolcsfak:
    termesDb = random.randint(1,11)
    print(f"{fa} - {termesDb} db termés")
    termesszam += termesDb
    if jotermes(termesDb)==True:
        jotermoFa+=1

atlag = termesszam/len(gyumolcsfak)

print(f"Összesen {termesszam} db termes volt a kertben.")
print(f"Átlagosan {round(atlag)} db termes volt a fákon.")
print(f"A kertben {jotermoFa} db fa volt ami elegendő (jó) termést hozott.")