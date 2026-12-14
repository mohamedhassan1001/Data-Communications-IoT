import zlib

def parity_bit(data):
    binary = ''.join(format(byte, '08b')
                     for byte in data.encode('utf-8'))

    ones = binary.count('1')

    parity = ones % 2

    return parity


def crc32(data):
    encoded_data = data.encode("utf-8")

    crc = zlib.crc32(encoded_data)

    return format(crc, "08x")


def internet_checksum(data):

    encoded_data = data.encode("utf-8")

    if len(encoded_data) % 2 != 0:
        encoded_data += b"\x00"

    total = 0

    for i in range(0, len(encoded_data), 2):

        word = (encoded_data[i] << 8) + encoded_data[i + 1]

        total += word

        total = (total & 0xFFFF) + (total >> 16)

    checksum = (~total) & 0xFFFF

    return format(checksum, "04X")
