import socket
import subprocess
import platform
import ipaddress
from concurrent.futures import ThreadPoolExecutor, as_completed


def get_local_ip():
    """
    Get the computer's local IP address.
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

        # This doesn't actually send data.
        sock.connect(("8.8.8.8", 80))

        local_ip = sock.getsockname()[0]

        sock.close()

        return local_ip

    except Exception:
        return None


def ping_device(ip):
    """
    Ping an IP address and return whether it is reachable.
    """

    system = platform.system().lower()

    if system == "windows":
        command = [
            "ping",
            "-n",
            "1",
            "-w",
            "300",
            str(ip)
        ]
    else:
        command = [
            "ping",
            "-c",
            "1",
            "-W",
            "1",
            str(ip)
        ]

    try:
        result = subprocess.run(
            command,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        return result.returncode == 0

    except Exception:
        return False


def scan_network(network):
    """
    Scan all usable IP addresses in the network.
    """

    online_devices = []

    print(f"\nScanning network: {network}")
    print("-" * 40)

    with ThreadPoolExecutor(max_workers=50) as executor:

        tasks = {
            executor.submit(ping_device, ip): ip
            for ip in network.hosts()
        }

        for task in as_completed(tasks):

            ip = tasks[task]

            try:
                if task.result():
                    online_devices.append(str(ip))
                    print(f"{ip:<16} ONLINE")

            except Exception:
                pass

    return online_devices


def main():

    print("=" * 40)
    print("       LOCAL NETWORK SCANNER")
    print("=" * 40)

    local_ip = get_local_ip()

    if not local_ip:
        print("Could not determine local IP address.")
        return

    print(f"\nYour local IP: {local_ip}")

    # Assuming a /24 local network.
    network = ipaddress.ip_network(
        f"{local_ip}/24",
        strict=False
    )

    devices = scan_network(network)

    print("\n" + "=" * 40)
    print("             SCAN RESULT")
    print("=" * 40)

    print(f"Network: {network}")
    print(f"Devices found: {len(devices)}")

    if devices:
        print("\nOnline devices:")

        for device in sorted(devices, key=ipaddress.ip_address):
            print(f"  {device}")

    else:
        print("\nNo reachable devices found.")

    print("\nScan completed.")


if __name__ == "__main__":
    main()