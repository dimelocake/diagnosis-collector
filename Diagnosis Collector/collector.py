import psutil
import json
import datetime
import os

def get_cpu_info():
    '''
    Returns CPU usage percent and core counts.
    interval=1 samples the CPU for 1 second.
    logical=False returns physical cores only.
    '''
    
    return {
        "cpu_percent": psutil.cpu_percent(interval=1),
        "cpu_cores": psutil.cpu_count(),
        "cpu_cores_physical": psutil.cpu_count(logical=False)
    }

def get_memory_info():
    '''
    Returns memory stats in gigabytes and usage percentage.
    Bytes are divided by 1024^3 to convert to GB.
    '''
    mem = psutil.virtual_memory()
    return {
        "total_gb": round(mem.total / (1024 ** 3), 2),
        "available_gb": round(mem.available / (1024 ** 3), 2),
        "used_gb": round(mem.used / (1024 ** 3), 2),
        "percent_used": mem.percent
    }

def get_process_info():
    '''    
    Returns the top 10 processes by memory consumption.
    Uses a try/except around each process read.
    Sorted descending so the heaviest consumers appear first
    in the graph visualization downstream.
    '''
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

    # Sort descending so top memory consumers appear first
    processes.sort(key=lambda p: p['memory_percent'], reverse=True)
    return processes[:10]

def collect_diagnostics():
    '''Calls all collector functions, bundles results
    into a single dictionary, and writes a timestamped JSON file.
    Also returns the dictionary so callers can use the data in
    memory without re-reading the file.
    '''
    # Capture once and reuse — calling now() to avoid
    # slightly different timestamps for the same diagnostic run 
    timestamp = datetime.datetime.now().isoformat()

    diagnostics = {
        "timestamp": timestamp,
        "cpu": get_cpu_info(),
        "memory": get_memory_info(),
        "processes": get_process_info(),
    }

    # Anchor output path to script location, not the calling terminal's
    # working directory — to make the script location-independent    

    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(output_dir, exist_ok=True)

    # Colons are illegal in filenames on most OSes — replace with dashes

    filename = f"{output_dir}/diagnostics_{timestamp.replace(':', '-')}.json"

    with open(filename, "w") as f:
        # indent=4 for readability, default=str as a safety net
        # for any types json.dump doesn't natively handle    
        json.dump(diagnostics, f, indent=4, default=str)

    print(f"Diagnostics saved to {filename}")

    # Write index.json so the dashboard can find the latest file without parsing directory listings
  
    index_path = os.path.join(output_dir, "index.json")
    with open(index_path, "w") as f:
        json.dump({"latest": os.path.basename(filename)}, f)

    return diagnostics

if __name__ == "__main__":
        # Guard ensures collect_diagnostics() only fires when this file is run directly
    collect_diagnostics()
    