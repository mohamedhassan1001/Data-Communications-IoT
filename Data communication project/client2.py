import socket

from error_detection import parity_bit
from error_detection import crc32
from error_detection import internet_checksum

HOST = "127.0.0.1"
PORT = 5001


def verify_packet(packet):

    parts = packet.split("|")

    sensor_id = parts[0]
    data = parts[1]
    controls = parts[2].split(";")

    old_parity = controls[0].split(":")[1]
    old_crc = controls[1].split(":")[1]
    old_checksum = controls[2].split(":")[1]

    new_parity = str(parity_bit(data))
    new_crc = crc32(data)
    new_checksum = internet_checksum(data)

    print("Sensor ID:", sensor_id)
    print("Received data:", data)

    print("\nParity Bit")
    print("Original:", old_parity)
    print("Calculated:", new_parity)

    if old_parity == new_parity:
        print("No error detected")
    else:
        print("Error detected")

    print("\nCRC-32")
    print("Original:", old_crc)
    print("Calculated:", new_crc)

    if old_crc.upper() == new_crc.upper():
        print("No error detected")
    else:
        print("Error detected")

    print("\nInternet Checksum")
    print("Original:", old_checksum)
    print("Calculated:", new_checksum)

    if old_checksum.upper() == new_checksum.upper():
        print("No error detected")
    else:
        print("Error detected")


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as monitor:

    monitor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    monitor.bind((HOST, PORT))
    monitor.listen(1)

    print("Monitoring started.")
    print("Listening on", HOST, PORT)

    while True:
        conn, addr = monitor.accept()

        with conn:
            print("Gateway connected:", addr)

            with conn.makefile("r", encoding="utf-8") as stream:

                for message in stream:
                    packet = message.rstrip("\n")
                    verify_packet(packet)