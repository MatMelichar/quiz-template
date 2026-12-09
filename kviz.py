otazky = [
    {
        "otazka": "Co znamená zkratka CPU?",
        "moznosti": {
            "a": "Centrální procesorová jednotka",
            "b": "Paměť počítače",
            "c": "Program pro internet",
        },
        "spravna_odpoved": "a",
    },
    {
        "otazka": "Jak se nazývá základní jednotka informace?",
        "moznosti": {
            "a": "Metr",
            "b": "Bit",
            "c": "Liter",
        },
        "spravna_odpoved": "b",
    },
    {
        "otazka": "Který program slouží k psaní textu?",
        "moznosti": {
            "a": "Textový editor",
            "b": "Kalkulačka",
            "c": "Antivirový program",
        },
        "spravna_odpoved": "a",
    },
    {
        "otazka": "Co je z nabídky hardware?",
        "moznosti": {
            "a": "Klávesnice",
            "b": "BIOS",
            "c": "Windows",
        },
        "spravna_odpoved": "a",
    },
]

skore = 0
maximalni_skore = len(otazky)

# Výpis a vyhodnocení všech otázek
for polozka in otazky:
    print(polozka["otazka"])
    print("a) " + polozka["moznosti"]["a"])
    print("b) " + polozka["moznosti"]["b"])
    print("c) " + polozka["moznosti"]["c"])

    odpoved = input("Zadej písmeno odpovědi (a, b nebo c): ")

    if odpoved == polozka["spravna_odpoved"]:
        print("Správně!")
        skore = skore + 1
    else:
        print("Špatně!")

    print()

print("Získal/a jsi " + str(skore) + " ze " + str(maximalni_skore) + " bodů.")
