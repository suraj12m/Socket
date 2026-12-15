import socket
from concurrent.futures import ThreadPoolExecutor
import threading
import itertools

GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
BOLD = "\033[1m"
PURPLE = "\033[95m"
RESET = "\033[0m"

stop = threading.Event()

def loading():

    animation = itertools.cycle(["/", "\\", "|", "-"])

    while not stop.is_set():

        with lock:
            print(
                f"\r{BOLD}{CYAN}[*] SCANNING {next(animation)} {RESET}",
                end="",
                flush=True
                )



lock=threading.Lock()

target="127.0.0.1"

def scan_port(port):
    try:
        s=socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )
        s.settimeout(0.5)
        result=s.connect_ex((target,port))
        if result==0:
            with lock:
                print(f"\r {GREEN}[+] port {RED}{port}{GREEN} : OPEN{RESET}")
        
        s.close()
    except OSError as e:
        print(f"{RED}Port {YELLOW}{port}{RED} : Error - {e}{RESET}")


print(f"{YELLOW}Scanning Target: {RED}{target}{RESET}")
print("-"*40)

spin = threading.Thread(target=loading)
spin.start()

with ThreadPoolExecutor(max_workers=100) as executor:
    executor.map(scan_port,range(1,65536))

stop.set()
spin.join()


print("\033[2K\r", end="", flush=True)

print("-"*40)
print(f"{BOLD}{PURPLE}Scanning Completed!{RESET}")