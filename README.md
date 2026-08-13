# Local Network Device Scanner

A simple Python-based tool that scans a local network and identifies active devices by their IP addresses.

## 🚀 Features

* Scan devices available on the local network
* Automatically detect the local IP address
* Determine the local network range
* Check which IP addresses are active
* Display discovered devices in the terminal
* Lightweight and easy to run
* Built using Python's standard libraries

## 🛠️ Technologies Used

* **Python 3**
* `socket`
* `ipaddress`
* `subprocess`
* `concurrent.futures`

## 📋 Requirements

* Python 3.x
* Windows, Linux, or macOS
* Connected to a local network

Check your Python version:

```bash
python --version
```

## 📥 Installation

Clone the repository:

```bash
git clone https://github.com/NaveenThomas22/Local-Network-Device-Scanner.git
```

Navigate to the project:

```bash
cd Local-Network-Device-Scanner
```

## ▶️ Usage

Run the scanner:

```bash
python scanner.py
```

The program detects the local network and scans available IP addresses.

Example output:

```text
Scanning local network...

192.168.220.35
192.168.220.41
192.168.220.44
192.168.220.55
192.168.220.110

Scan completed.
```

## 🔍 How It Works

The scanner follows these basic steps:

1. Detects the computer's local IP address.
2. Determines the network range.
3. Generates IP addresses within that range.
4. Checks each IP address to determine whether a device is reachable.
5. Displays the active IP addresses.
6. Reports when the scan is completed.

## 📁 Project Structure

```text
Local-Network-Device-Scanner/
│
├── scanner.py
├── README.md
└── .gitignore
```

## ⚠️ Disclaimer

This project is intended for **educational purposes and authorized network administration only**.

Only scan networks and devices that you own or have explicit permission to test.

## 🔮 Future Improvements

Possible improvements include:

* Display device hostnames
* Detect MAC addresses
* Identify device manufacturers
* Show open ports
* Add a graphical user interface
* Export scan results to CSV/JSON
* Add continuous network monitoring
* Detect newly connected and disconnected devices
* Improve scanning speed with asynchronous networking

## 📄 License

This project is available for educational and personal use.
