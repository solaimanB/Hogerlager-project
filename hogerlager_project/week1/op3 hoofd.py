from op21 import Deck
from op3 import Speler

def speel_week_3():
    print("hoger-lager: week3")
    naam = input("Wat is je naam? ")
    speler = Speler(naam)
    deck = Deck()
    print (f"Welkom, {speler.naam}! HET SPEL GAAT BEGINNEN!!!!!!")
    huidige_kaart = deck.trek_kaart()
    print(f"huidige kaart: {huidige_kaart}")
    keuze = input("Is de volgende kaart [H]oger of [L]ager? ").strip().upper()
    if keuze not in ["H", "L"]:
        print("Ongeldige invoer! Typ 'H' voor hoger en 'L' voor lager0")
        return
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
    else:
        print("\n HAHAHAHA LOSERRRRRRR!")
    print(f"Je score is: {speler.score}")
if __name__ == "__main__":
    speel_week_3()