# System Health Monitor

A lightweight Python CLI tool for real-time monitoring of system resources (**CPU**, **RAM**, and **Disk usage**), packaged as a **Docker** container for easy deployment on Linux servers or cloud environments like **Microsoft Azure**.

## Features
- Real-time tracking of CPU, Memory, and Disk utilization.
- Cross-platform support (Linux and Windows).
- Containerized with Docker for consistent execution across environments.

## Technologies Used
- **Python 3.11** (`psutil` library)
- **Docker**
- **Linux / Bash**

## How to Run

### Option 1: Using Python locally
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd system-health-monitor
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the script:
   ```bash
   python monitor.py
   ```

### Option 2: Using Docker
1. Build the Docker image:
   ```bash
   docker build -t system-health-monitor .
   ```
2. Run the container:
   ```bash
   docker run --rm system-health-monitor
   ```
