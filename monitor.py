import psutil
import time
import requests

cpu = psutil.cpu_percent()
ram = psutil.virtual_memory().percent
disk = psutil.disk_usage("/").percent

#网速计算 
def net_speed():

    old = psutil.net_io_counters()
    time.sleep(1)
    new = psutil.net_io_counters()

    download = (new.bytes_recv - old.bytes_recv) / 1024 / 1024
    upload = (new.bytes_sent - old.bytes_sent) / 1024 / 1024

    return download, upload

#函数
def get_cpu_status(cpu):
    if cpu >= 80:
        return cpu, "red", "🔥"
    elif cpu >= 60:
        return cpu, "yellow", "⚠️"
    else:
        return cpu, "green", "✅"
    
def get_ram_status(ram):
    if ram >= 80:
        return ram, "red", "🔥"
    elif ram >= 60:
        return ram, "yellow", "⚠️"
    else:
        return ram, "green", "✅"
    
def get_disk_status(disk):
    if disk >= 80:
        return disk, "red", "🔥"
    elif disk >= 60:
        return disk, "yellow", "⚠️"
    else:
        return disk, "green", "✅"
