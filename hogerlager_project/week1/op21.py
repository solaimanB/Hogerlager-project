import random
from op2 import Kaart

class Deck:
    def __init__(self):
        self.kaarten = []
        self._vul_deck()
        self.schudden()
    def _vul_deck(self):
        kleuren = ["Harten", "Ruiten", "Klaveren", "Schoppen"]
        for kleur in kleuren:
            for waarde in range(2, 15):
                nieuwe_kaart = Kaart(kleur, waarde)
                self.kaarten.append(nieuwe_kaart)
    def schudden(self):
                random.shuffle(self.kaarten)
    def trek_kaart(self):
        if len(self.kaarten) > 0:
         return self.kaarten.pop(0)
        return None