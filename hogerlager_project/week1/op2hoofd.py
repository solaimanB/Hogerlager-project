from op21 import Deck

mijn_deck = Deck()

print(f"Totaal aantal kaarten in het deck zijn: {len(mijn_deck.kaarten)}\n")
print("Hier is het geschudde deck van 52 kaarten:")

for index, kaart in enumerate(mijn_deck.kaarten, start=1):
    print(f"{index}. {kaart}")