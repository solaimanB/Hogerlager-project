class Speler:
    def __init__(self, naam: str):
        self.naam = naam
        self.score = 0
    def verhoog_score (self):
        self.score += 1
    def __str__(self):
        return f"speler: {self.naam} | score: {self.score}"
