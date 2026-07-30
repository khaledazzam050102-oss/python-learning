# Tentamen 2024-03-13 Uppgift 7 (3p)

import matplotlib.pyplot as plt
print('Uppgift 7\n')
personbok = ['Peter','Lisa','Erik','Elsa','Emma']
betygsbok = [[55, 88, 97,72, 98, 96],
            [82, 95, 99,67, 82, 91], 
            [54, 65, 74,68, 78, 75], 
            [97, 81, 88,90, 80, 73], 
            [79, 87, 96,76, 84, 93]]
# Skriv din kod här:
medelet =[]

print("  Namn  Medelbetyg  Lägsta betyg  Högsta betyg") 
print("-"*30)

for i in range(len(betygsbok)):
    betyg = betygsbok[i]                
    medel= sum(betyg)/len(betyg)
    minsta = min (betyg)
    maxa = max(betyg)
    print("-"*30)
    medelet.append(medel)
    print(f"  {personbok[i]} {medel:.0f}  {minsta}  {maxa}")

sil= []
mil =[]

for i in range(len(betygsbok)):
    m = min(betygsbok[i])
    s= max(betygsbok[i])
    sil.append(s)
    mil.append(m)

print(f"Medelbetyget för klassen är: {sum(medelet)/len(medelet)}")

print(f"Lägsta betyg för klassen är: {min(mil)}")

print (f"Högsta betyg för klassen är: {max(sil)}")
# Rita medelbetyg
x = range(len(personbok))

plt.bar(x, mil, width=0.2, label="Minsta betyg")
plt.bar([i+0.4 for i in x], sil, width=0.2, label="Högsta betyg")
plt.bar([i+0.2 for i in x], medelet, width=0.2, label="Medel av betygen")


plt.title("Betygsstatistik")
plt.xlabel("Elever")
plt.ylabel("Poäng")
plt.legend()
plt.grid(True)
plt.show()