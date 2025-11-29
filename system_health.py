#!/usr/bin/env python3

import psutil
import logging
from datetime import datetime

# Thresholds
CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 90
PROCESS_THRESHOLD = 300

# Configure logging
logging.basicConfig(
    filename="system_health.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def check_cpu():
    cpu = psutil.cpu_percent(interval=1)
    if cpu > CPU_THRESHOLD:
        logging.warning(f"High CPU usage detected: {cpu}%")
        print(f"Alert! High CPU usage: {cpu}%")
    return cpu

def check_memory():
    memory = psutil.virtual_memory().percent
    if memory > MEMORY_THRESHOLD:
        logging.warning(f"High Memory usage detected: {memory}%")
        print(f"Alert! High Memory usage: {memory}%")
    return memory

def check_disk():
    disk = psutil.disk_usage('/').percent
    if disk > DISK_THRESHOLD:
        logging.warning(f"High Disk usage detected: {disk}%")
        print(f"Alert! High Disk usage: {disk}%")
    return disk

def check_processes():
    process_count = len(psutil.pids())
    if process_count > PROCESS_THRESHOLD:
        logging.warning(f"High number of running processes: {process_count}")
        print(f"Alert! Too many processes: {process_count}")
    return process_count

if __name__ == "__main__":
    print("Checking system health...")
    cpu = check_cpu()
    memory = check_memory()
    disk = check_disk()
    processes = check_processes()
    
    # Log all metrics
    logging.info(f"CPU: {cpu}%, Memory: {memory}%, Disk: {disk}%, Processes: {processes}")
    
    print("Monitoring done.")

