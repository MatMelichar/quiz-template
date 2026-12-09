pocet_kladnych = 0

for _ in range(5):
    cislo = int(input("Zadej celé číslo: "))
    if cislo > 0:
        pocet_kladnych += 1

print("Počet kladných čísel:", pocet_kladnych)
