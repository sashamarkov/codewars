def scanner(qrcode):
    return QRScanner(qrcode).scan()
​
class QRScanner:
    BITS_NEEDED = 76
​
    def __init__(self, qrcode):
        self.qrcode = qrcode
​
    def scan(self):
        return ByteModeDecoder(QRReader(self.qrcode).read()[:self.BITS_NEEDED]).decode()
    
class ByteModeDecoder:
    MODE_LEN, LENGTH_LEN, CHAR_LEN = 4, 8, 8
    HEADER_LEN = MODE_LEN + LENGTH_LEN
​
    def __init__(self, bits):
        self.bits = bits
​
    def _int(self, start, count):
        return int(''.join(map(str, self.bits[start:start + count])), 2)
​
    def decode(self):
        length = self._int(self.MODE_LEN, self.LENGTH_LEN)
        return ''.join(
            chr(self._int(self.HEADER_LEN + i * self.CHAR_LEN, self.CHAR_LEN))
            for i in range(length)
        )
​
class QRReader:
    def __init__(self, matrix):
        self.matrix = matrix
        self.size = len(matrix)
        self.zone = ServiceZone(self.size)
​
    def read(self):
        bits = []
        up = True
        for x in range(self.size - 1, 0, -2):
            rows = range(self.size - 1, -1, -1) if up else range(self.size)
            for y in rows:
                for xx in (x, x - 1):
                    if xx >= 0 and not self.zone.contains(xx, y):
                        bits.append(Mask(xx, y).apply(self.matrix[y][xx]))
            up = not up
        return bits
​
class Mask:
    def __init__(self, x, y):
        self.x = x
        self.y = y
​
    def apply(self, bit):
        return bit ^ ((self.x + self.y) % 2 == 0)
​
​
class ServiceZone:
    def __init__(self, size):
        self.size = size
​
    def contains(self, x, y):
        return (
            (x <= 8 and y <= 8)
            or (x <= 8 and y >= self.size - 8)
            or (x >= self.size - 8 and y <= 8)
            or x == 6
            or y == 6
        )
​