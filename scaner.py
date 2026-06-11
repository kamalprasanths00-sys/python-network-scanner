import socket
import time

target = input("Target IP: ")

print(f"Scanning {target}...")
start = time.time()

for port in range(1, 8081):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        result = s.connect_ex((target, port))

        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "unknown"

            print(f"[OPEN] Port {port} ({service})")

        s.close()

    except KeyboardInterrupt:
        print("\nScan stopped.")
        break

end = time.time()
print(f"\nScan completed in {round(end-start,2)} seconds")
