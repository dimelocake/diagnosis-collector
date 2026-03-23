import psutil
import json
import datetime
import os

def get_cpu_info():
    return {
        "cpu_percent": psutil.cpu_percent(interval=1),
        "cpu_cores": psutil.cpu_count(),
        "cpu_cores_physical": psutil.cpu_count(logical=False)
    }

def get_memory_info():
    mem = psutil.virtual_memory()
    return {
        "total_gb": round(mem.total / (1024 ** 3), 2),
        "available_gb": round(mem.available / (1024 ** 3), 2),
        "used_gb": round(mem.used / (1024 ** 3), 2),
        "percent_used": mem.percent
    }

def get_process_info():
    processes = []

    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent', 'status']):
        try:
            info = proc.info
            if info['name'] and info['name'] != '':
                processes.append({
                    "pid": info['pid'],
                    "name": info ['name'],
                    "cpu_percent": info['cpu_percent'],
                    "memory_percent": round(info['memory_percent'], 2),
                    "status": info['status']

                })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    processes.sort(key=lambda p: p['memory_percent'], reverse=True)
    return processes[:10]

def collect_diagnostics():
    timestamp = datetime.datetime.now().isoformat()

    diagnostics = {
        "timestamp": timestamp,
        "cpu": get_cpu_info(),
        "memory": get_memory_info(),
        "processes": get_process_info(),
    }

    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(output_dir, exist_ok=True)

    filename = f"{output_dir}/diagnostics_{timestamp.replace(':', '-')}.json"

    with open(filename, "w") as f:
        json.dump(diagnostics, f, indent=4, default=str)

    print(f"Diagnostics saved to {filename}")
    return diagnostics

if __name__ == "__main__":
    collect_diagnostics()