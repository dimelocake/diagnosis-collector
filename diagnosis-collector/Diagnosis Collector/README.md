# Diagnosis Collector

Lightweight Python tool that captures a real-time snapshot of system health
and exports it as a structured JSON file.

## Why it exists

Automates system data collection — CPU load, memory pressure, and the top resource-consuming
processes — into a single timestamped report that any tool or person can read when systems suddenly fail.

## How to run
```bash
python3 collector.py
```

Output is saved to the `output/` folder automatically.

## Example output
```json
{
    "timestamp": "2026-03-22T21:45:03.123456",
    "cpu": {
        "cpu_percent": 12.5,
        "cpu_cores": 4,
        "cpu_cores_physical": 2
    },
    "memory": {
        "total_gb": 7.6,
        "available_gb": 3.2,
        "used_gb": 4.4,
        "percent_used": 57.8
    },
    "processes": [
        {
            "pid": 1234,
            "name": "code",
            "cpu_percent": 4.2,
            "memory_percent": 3.11,
            "status": "sleeping"
        }
    ]
}
```

## Tech

- **Python 3** — core language
- **psutil** — system and process metrics
- **json** — structured output serialization
- **os / datetime** — file handling and timestamping

## Part of

Personal project for portfolio and practice.