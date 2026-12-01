class Kaart:
    def __init__(self, kleur: str, waarde: int):
        self.kleur = kleur
        self.waarde = waarde
    def __str__(self):
        namen = { 11: "Boer", 12: "Vrouw", 13: "Heer", 14: "Aas"}
        waarde_naam = namen.get(self.waarde, str(self.waarde))
        return f"{waarde_naam} van {self.kleur}"
