from op21 import Deck
from op3 import Speler
from database import sla_score_op, toon_top_5

def speel_week_3():
    print("Welkom bij hoger-lager: week4")
    naam = input("Wat is je naam? ")

    if not naam:
        naam = "Speler"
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
                print("Ongeldige invoer! Typ 'H' voor hoger en 'L' voor lager. Alles moet voorgekouwd worden deze tijden he?")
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

                sla_score_op(speler.naam,speler.score)
                toon_top_5()
                break

        while True:
            opnieuw = input("\nWil je nog een keer verliezen? ([J]a / [N]ee): ").strip().upper()
            if opnieuw in ["J", "N"]:
                break
            print("Ongeldige invoer kies: 'J' of 'N' bro is niet zo moeilijk")
        if opnieuw != 'J':
            print(
                f"\nGecondoleerd met je verlies, {speler.naam}! Zie je tot de volgende keer dat je PS5 wordt afgepakt.")
            break
if __name__ == "__main__":
    speel_week_3()

#ik heb alles getest en ervoor gezord dat een lege invoer bij naam er voor zorgt voor dat je als naam 'speler' krijgt
