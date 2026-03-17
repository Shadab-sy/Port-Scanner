# 🔍 Advanced Port Scanner

A fast and efficient multithreaded port scanner built in Python. This tool scans a target host to identify open ports, detect common services, and optionally grab service banners.

---

## 🚀 Features

* ⚡ **Multithreaded scanning** for high performance
* 🌐 Supports **hostname and IP address scanning**
* 🔎 Detects **common services** (HTTP, SSH, FTP, etc.)
* 📡 Optional **banner grabbing**
* 📊 **Custom port range scanning**
* 🧵 Adjustable number of threads
* 📝 Save results to a file
* 🔍 Verbose mode for detailed output

---

## 🛠️ Requirements

* Python 3.x
* No external libraries required (uses built-in modules)

---

## 📂 Project Structure

```
port_scanner.py   # Main script
README.md         # Documentation
```

---

## ⚙️ Usage

Run the script using:

```
python port_scanner.py <hostname> [options]
```

### Example

```
python port_scanner.py scanme.nmap.org
```

---

## 🔧 Available Options

| Option            | Description                       |
| ----------------- | --------------------------------- |
| `-s`, `--start`   | Start port (default: 1)           |
| `-e`, `--end`     | End port (default: 1024)          |
| `-t`, `--timeout` | Timeout in seconds (default: 1.0) |
| `-T`, `--threads` | Number of threads (default: 100)  |
| `-b`, `--banner`  | Enable banner grabbing            |
| `-v`, `--verbose` | Show closed ports                 |
| `-o`, `--output`  | Save results to file              |

---

## 🧪 Example Commands

### Scan default ports

```
python port_scanner.py example.com
```

### Scan custom port range

```
python port_scanner.py example.com -s 20 -e 1000
```

### Enable banner grabbing

```
python port_scanner.py example.com -b
```

### Save results to file

```
python port_scanner.py example.com -o results.txt
```

### Verbose scan

```
python port_scanner.py example.com -v
```

---

## 📌 How It Works

* Uses Python `socket` module to attempt connections
* Implements `ThreadPoolExecutor` for concurrent scanning
* Identifies open ports using TCP connect method
* Optionally reads service banners for deeper inspection

---

## ⚠️ Disclaimer

This tool is intended for **educational purposes only**.
Do not use it to scan systems without proper authorization.

---

## 👨‍💻 Author

Shadab Sayyed

---

## ⭐ Contribute

Feel free to fork this repository and improve the tool!

---
