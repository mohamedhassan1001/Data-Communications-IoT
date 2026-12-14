
import socket

from error_injection import bit_flip
from error_injection import character_substitution
from error_injection import multiple_bit_flips

HOST = "127.0.0.1"
SERVER_PORT = 5000
MONITOR_PORT = 5001

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:

    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server.bind((HOST, SERVER_PORT))
    server.listen(1)

    print("Gateway started.")
    print("Listening on", HOST, SERVER_PORT)

    while True:

        print("\nSelect error type")
        print("0. No error")
        print("1. Bit Flip")
        print("2. Character Substitution")
        print("3. Multiple Bit Flips")

        choice = input("Enter your choice: ")

        if choice not in ["0", "1", "2", "3"]:
            print("Invalid choice")
            continue

        print("Waiting for sensor...")

        conn, addr = server.accept()

        with conn:

            print("Sensor connected:", addr)

            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as monitor:

                monitor.connect((HOST, MONITOR_PORT))

                with conn.makefile("r", encoding="utf-8") as stream:

                    for message in stream:

                        packet = message.rstrip("\n")

                        parts = packet.split("|")

                        sensor_id = parts[0]
                        data = parts[1]
                        controls = parts[2]

                        print("Original data:", data)

                        if choice == "0":
                            new_data = data
                            print("No error applied")

                        elif choice == "1":
                            new_data = bit_flip(data)
                            print("Bit Flip applied")

                        elif choice == "2":
                            new_data = character_substitution(data)
                            print("Character Substitution applied")

                        else:
                            new_data = multiple_bit_flips(data)
                            print("Multiple Bit Flips applied")

                        print("Modified data:", new_data)

                        new_packet = sensor_id + "|" + new_data + "|" + controls

                        monitor.sendall((new_packet + "\n").encode("utf-8"))

                        print("Forwarded packet:", new_packet)
