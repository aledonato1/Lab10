from dataclasses import dataclass


@dataclass
class Collegamento:
    id_filiale_1: int
    id_filiale_2: int
    somma_importi: float
    num_bonifici: int

    def __eq__(self, other):
        return (isinstance(other, Collegamento)
                and self.id_filiale_1 == other.id_filiale_1
                and self.id_filiale_2 == other.id_filiale_2)

    def __hash__(self):
        return hash((self.id_filiale_1, self.id_filiale_2))