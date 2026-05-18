import random

def skapa_ansikte(ogon, mun, ram):
    """
    Skapar ett ASCII-ansikte som en sträng.
    """
    return ram[0] + ogon + mun + ogon + ram[1]


def slumpa_ansikte():
    """
    Skapar ett slumpmässigt ansikte.
    """

    ogon_lista = ["o", "-", "^", "x", "T", ">", "@"]
    mun_lista = ["_", "o", "^", "x", "T"]
    ram_lista = ["()", "[]", "{}", "<>", "()]", "[)"]

    ogon = random.choice(ogon_lista)
    mun = random.choice(mun_lista)
    ram = random.choice(ram_lista)

    return skapa_ansikte(ogon, mun, ram)

def skriv_ut_kluster(bredd, hojd, ansikte):
    """
    Skriver ut ett kluster (rutnät) av samma ansikte.
    """

    for rad in range(hojd):
        for kolumn in range(bredd):
            print(ansikte, end=" ")
        print()


def skriv_ut_slumpkluster(bredd, hojd):
    """
    Skriver ut ett kluster med slumpade ansikten.
    """

    for rad in range(hojd):
        for kolumn in range(bredd):
            print(slumpa_ansikte(), end=" ")
        print()

ogon_alternativ = ["o", "-", "^", "x", "T", ">", "@"]
mun_alternativ = ["_", "o", "^", "x", "T"]
ram_alternativ = ["()", "[]", "{}", "<>", "()]", "[)"]


def skapa_eget_ansikte():
    """
    Låter användaren designa ett eget ansikte.
    """

    print("\nVälj ögon:")
    for i in range(len(ogon_alternativ)):
        print(i + 1, ".", ogon_alternativ[i])

    ogon_val = int(input("Val: "))
    ogon = ogon_alternativ[ogon_val - 1]

    print("\nVälj mun:")
    for i in range(len(mun_alternativ)):
        print(i + 1, ".", mun_alternativ[i])

    mun_val = int(input("Val: "))
    mun = mun_alternativ[mun_val - 1]

    print("\nVälj ram:")
    for i in range(len(ram_alternativ)):
        print(i + 1, ".", ram_alternativ[i])

    ram_val = int(input("Val: "))
    ram = ram_alternativ[ram_val - 1]

    ansikte = skapa_ansikte(ogon, mun, ram)

    print("\nDitt ansikte:", ansikte)

    return ansikte


def skapa_kluster():
    """
    Låter användaren skapa ett kluster med samma ansikte.
    """

    ansikte = skapa_eget_ansikte()

    bredd = int(input("Ange bredd: "))
    hojd = int(input("Ange höjd: "))

    skriv_ut_kluster(bredd, hojd, ansikte)


def visa_slump_ansikte():
    """Visar ett slumpmässigt ansikte."""

    print("\nSlumpat ansikte:")
    print(slumpa_ansikte())


def visa_slumpkluster():
    """
    Skapar ett kluster med slumpade ansikten.
    """

    bredd = int(input("Ange bredd: "))
    hojd = int(input("Ange höjd: "))

    skriv_ut_slumpkluster(bredd, hojd)

def farglagg_ansikte(ansikte, farg_kod):
    """
    Lägger till ANSI-färgkoder runt ett ansikte.
    """

    return farg_kod + ansikte + "\033[0m"

def huvudprogram():
    """Huvudprogrammet som styr menyn."""

    while True:

        print("\n--- ASCII-ANSIKTEN ---")
        print("1. Skapa eget ansikte")
        print("2. Skapa kluster (samma ansikte)")
        print("3. Slumpa ett ansikte")
        print("4. Slumpa kluster (blandade ansikten)")
        print("5. Avsluta")

        val = input("Välj: ")

        if val == "1":
            skapa_eget_ansikte()

        elif val == "2":
            skapa_kluster()

        elif val == "3":
            visa_slump_ansikte()

        elif val == "4":
            visa_slumpkluster()

        elif val == "5":
            print("Hej då!")
            break
        
        else:
            print("Ogiltigt val, försök igen.")

if __name__ == "__main__":
    huvudprogram()
