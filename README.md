# IT Assistant Chatbot (Python Automation Tool)

## Overview

This project is a lightweight Python-based automation chatbot that runs in the terminal.
It provides system monitoring, basic automation commands, and a foundation for building security and IT operations tools.

It was built as a learning project to simulate real-world IT support and SOC-style automation workflows.

---

## Features

* CPU usage monitoring
* Memory usage tracking
* Disk space reporting
* System information display
* Current time output
* Command-based chatbot interface
* Extensible command system (dictionary-based architecture)

---

## Example Commands


cpu
memory
disk
system
time
help
exit


---

## Architecture

The bot uses a simple command dispatcher pattern:

* User input is mapped to Python functions
* Functions return system data using `psutil` and `platform`
* Output is displayed in a terminal chat interface

This structure allows easy scaling for:

* automation tasks
* security monitoring
* system administration tools

---

## Tech Stack

* Python 3
* psutil (system monitoring)
* platform (system info)
* datetime (timestamps)

---

## How to Run


pip install psutil
python3 chatbot.py


---

## Future Improvements

* Log file monitoring (security events)
* Alert system for CPU/memory thresholds
* File-based reporting system
* Discord/Slack bot integration
* Web dashboard (FastAPI)
* AI-powered response layer

---

## Purpose

This project demonstrates:

* Python automation skills
* system monitoring knowledge
* command-based interface design

## Author

Marcus Anderson  
IT Systems Administrator |Cyberseurity & Automation (Python)

Focused on IT automation, cybersecurity tooling, and system monitoring solutions.* early-stage DevSecOps thinking

