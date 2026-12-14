
import socket

from error_detection import parity_bit
from error_detection import crc32
from error_detection import internet_checksum

HOST = "127.0.0.1"
PORT = 5000

sensor_id = "SENSOR_01"

data = "TEMP=28.5;HUM=65;AIR=42"

parity = parity_bit(data)
crc = crc32(data)
checksum = internet_checksum(data)

packet = f"{sensor_id}|{data}|M1:{parity};M2:{crc};M3:{checksum}"

print("Original data:", data)
print("Parity Bit:", parity)
print("CRC-32:", crc)
print("Internet Checksum:", checksum)
print("Packet:", packet)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:

    client.connect((HOST, PORT))

    client.sendall((packet + "\n").encode("utf-8"))

    print("Packet sent successfully.")
