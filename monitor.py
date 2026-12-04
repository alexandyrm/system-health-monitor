import psutil
import time
from datetime import datetime

def check_system_health():
    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] CPU: {cpu_usage}% | RAM: {memory.percent}% | Disk: {disk.percent}%", flush=True)

if __name__ == "__main__":
    print("Starting System Health Monitor... (Press Ctrl+C to stop)", flush=True)
    try:
        while True:
            check_system_health()
            time.sleep(5)
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")
