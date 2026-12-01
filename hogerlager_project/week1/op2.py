class Kaart:
    def __init__(self, kleur: str, waarde: int):
        self.kleur = kleur
        self.waarde = waarde
    def __str__(self):
        namen = { 11: "Boer(11)", 12: "Vrouw(12)", 13: "Heer(13)", 14: "Aas(14)"}
        waarde_naam = namen.get(self.waarde, str(self.waarde))
        return f"{waarde_naam} van {self.kleur}"
