
class ByteArray:
    def __init__(self, data: bytes):
        self.data = data

    def to_string(self) -> str:
        return self.data.decode(encoding='sjis')

    def to_int(self) -> int:
        return int.from_bytes(self.data, byteorder='big')

    def dump(self) -> str:
        return ' '.join([f'{n:02x}' for n in self.data])

    def dump2(self, start: int, end: int) -> str:
        return ' '.join([f'{n:02x}' for n in self.data[start:end]])

    def substring(self, start:int , end:int):
        return ByteArray(self.data[start:end])
