# Port Scanner

Interactive Python port scanner for authorized hosts.

## Requirements

* Python 3.10+
* Linux / Kali Linux terminal
* Network access to the target host

## Install on Kali Linux

```bash
git clone [https://github.com/zunaira10/port-scanner.git](https://github.com/zunaira10/port-scanner.git)
cd port-scanner
python3 -m venv venv
source venv/bin/activate
pip install -e .
```

If virtual environment creation is blocked, install Kali's package first:

```bash
sudo apt update
sudo apt install python3-venv
```

## Usage

```bash
source venv/bin/activate
portscan
```

Or run directly:

```bash
python3 -m scanner.main
```
