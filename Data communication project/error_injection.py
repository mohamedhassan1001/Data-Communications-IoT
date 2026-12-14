def bit_flip(data):

    data_bytes = bytearray(data.encode("utf-8"))

    data_bytes[0] = data_bytes[0] ^ 1

    return data_bytes.decode("utf-8")
def character_substitution(data):

    new_data = "B" + data[1:]

    return new_data
def multiple_bit_flips(data):

    data_bytes = bytearray(data.encode("utf-8"))

    data_bytes[0] = data_bytes[0] ^ 1
    data_bytes[1] = data_bytes[1] ^ 1

    return data_bytes.decode("utf-8")