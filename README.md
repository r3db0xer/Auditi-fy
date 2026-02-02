# Wi-Fi Security Learning Toolkit (Lab Use Only)

This repository contains a collection of Python scripts and a graphical user interface (GUI) designed to demonstrate Wi-Fi and network security concepts in a **controlled laboratory environment**.

The toolkit is intended for cybersecurity students, researchers, and ethical security professionals who want to learn how wireless networks operate and how common vulnerabilities work.

---

## ⚠ Disclaimer

These scripts are created strictly for **educational and ethical purposes only**.

- Use them **only on networks and devices you own** or have explicit permission to test.
- Unauthorized testing on third-party networks is illegal and unethical.
- The author is not responsible for any misuse of this software.

---

## Project Overview

This toolkit includes multiple independent scripts that simulate real-world Wi-Fi security scenarios.  
A central GUI controller (`Master.py`) allows users to launch and manage all modules easily.

The project demonstrates:

- Active and passive Wi-Fi scanning  
- Network traffic analysis  
- Security awareness modules  
- Controlled demonstrations of common wireless vulnerabilities  

---

## Repository Structure

Typical files included:

- `Master.py` – Main graphical controller  
- `gui_launcher.py` – Optional safer GUI launcher  
- `active_scan.py` – Active Wi-Fi scanning  
- `passive_scan.py` – Passive Wi-Fi monitoring  
- Various educational security testing modules  
- `output/` – Folder where logs and results are saved  

---

# 🛠 Prerequisites & Dependencies

---

## Operating System

Recommended platforms:

- Kali Linux (preferred)  
- Parrot OS  
- Ubuntu or other Linux distributions  

> Windows is not recommended because most wireless security features depend on Linux drivers and tools.

---

## Hardware Requirements

For full functionality, you need:

- A Wi-Fi adapter that supports:
  - **Monitor Mode**
  - **Packet Injection** (optional but recommended)

---

## Python Version

- Python **3.8 or higher**

---

## Installing Dependencies

Install all required Python libraries using:

```bash
pip3 install -r requirements.txt
