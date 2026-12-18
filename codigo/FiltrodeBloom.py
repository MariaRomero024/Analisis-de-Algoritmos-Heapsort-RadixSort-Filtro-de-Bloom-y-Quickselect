class BloomFilter:
    def __init__(self, size=10):
        self.size = size
        self.bits = [0] * size

    def h1(self, p):
        return len(p) % self.size

    def h2(self, p):
        return (len(p) * 3) % self.size

    def insertar(self, p):
        self.bits[self.h1(p)] = 1
        self.bits[self.h2(p)] = 1

    def consultar(self, p):
        a = self.bits[self.h1(p)]
        b = self.bits[self.h2(p)]
        return a == 1 and b == 1

bloom = BloomFilter(size=10)
bloom.insertar("SOL")
bloom.insertar("LUNA")

print(bloom.consultar("PERRO"))
print(bloom.consultar("CASA"))
