class PseudoRandomGenerator:
    def __init__(self, seed=12345):
        self.seed = seed
        self.a = 1103515245   # Multiplicador
        self.c = 12345        # Incremento
        self.m = 2**31        # Módulo

    def next_int(self):
        """Gera o próximo número pseudoaleatório."""
        self.seed = (self.a * self.seed + self.c) % self.m
        return self.seed

    def next_float(self):
        """Gera um número pseudoaleatório entre 0 e 1."""
        return self.next_int() / self.m

    def set_seed(self, new_seed):
        """Define uma nova semente."""
        self.seed = new_seed
