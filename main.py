import socket
import concurrent.futures
import time

TARGET ="siakad.stekom.ac.id"
PORTS =range(1, 1025)
THREADS = 100


def scan_port(port):
    try:
         sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
         sock.settimeout(1)

         result = sock.connect_ex((TARGET,port))

         if result == 0:
              print(f"[+]port {port}is OPEN")

              sock.close()

    except Exception as e:
         print(f"[-]Error scanning port {port}: {e}")



def main():
    print(f"scanning {TARGET}...\n")
    start=time.time()

    with concurrent.futures.ThreadPoolExecutor(max_workers=THREADS) as executor:

         executor.map(scan_port, PORTS)

         end=time.time()
         print(f"\nScanning completed in {end-start:.2f} seconds.")

if __name__ == "__main__":
    main()
