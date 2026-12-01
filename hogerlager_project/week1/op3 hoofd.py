from op21 import Deck
from op3 import Speler

def speel_week_3():
    print("Welkom bij hoger-lager: week4")
    naam = input("Wat is je naam? ")
    speler = Speler(naam)

    while True:
        speler.score = 0
        deck = Deck()

        print(f"\nWelkom, {speler.naam}! HET SPEL GAAT BEGINNEN!!!!!!")
        huidige_kaart = deck.trek_kaart()

        while True:
            print(f"\nhuidige kaart: {huidige_kaart}")
            print(f"Resterende kaarten in deck: {len(deck.kaarten)}")

            if len(deck.kaarten) == 0:
                print("\nGefeliciteerd! Je hebt een spel gewonnen in een terminal. PS5 zeker afgepakt?")
                break

            keuze = input("Is de volgende kaart [H]oger of [L]ager? ").strip().upper()

            if keuze not in ["H", "L"]:
                print("Ongeldige invoer! Typ 'H' voor hoger en 'L' voor lager.")
                continue

            volgende_kaart = deck.trek_kaart()
            print(f"De getrokken kaart is: {volgende_kaart}")

            hoger = volgende_kaart.waarde > huidige_kaart.waarde
            lager = volgende_kaart.waarde < huidige_kaart.waarde
            gelijk = volgende_kaart.waarde == huidige_kaart.waarde

            goed_geraden = False
            if gelijk:
                print("Gelijkspel! Volgens mijn regels telt dit als goed.")
                goed_geraden = True
            elif keuze == 'H' and hoger:
                goed_geraden = True
            elif keuze == 'L' and lager:
                goed_geraden = True

            if goed_geraden:
                speler.verhoog_score()
                print("\n Je hebt het goed!")
                print(f"Je score is: {speler.score}")
                huidige_kaart = volgende_kaart
            else:
                print("\n HAHAHAHA LOSERRRRRRR!")
                print(f"\n je superduperlage score is: {speler.score}")
                break

        opnieuw = input("\nWil je nog een keer spelen? ([J]a / [N]ee): ").strip().upper()
        if opnieuw != 'J':
            print(
                f"\ngecondoleerd met je verlies, {speler.naam}! zie je tot de volgende keer dat je PS5 word afgepakt.")
            break
if __name__ == "__main__":
    speel_week_3()