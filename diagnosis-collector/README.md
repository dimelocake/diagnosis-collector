# Overall Project Summary

A three-part internal tool suite built to demonstrate system
observability, data visualization, and developer tooling skills.
Each project is building on the last.

## Projects

### 1. [Diagnosis Collector](./Diagnosis%20Collector/)
Python script that captures a real-time snapshot of system health data, such as
CPU load, memory pressure, and top processes. Then exports it as a
timestamped JSON file. The foundation of the project.

### 2. [Visualizer](./Visualizer/)
Reads the latest diagnostic snapshot and renders a directed graph using
Graphviz. Processes are grouped by application and color-coded by memory
usage where heavier consumers appear darker. Makes system load clearer to the eye.

### 3. [Dashboard](./Dashboard/)
A single HTML file that loads the latest diagnostic JSON and graph files,
presenting everything in one place. Summary cards, doughnut charts,
a process table, and the workflow graph that opens in any browser, no setup necessary.

## How to run the full pipeline

# 1. Collect system diagnostics


# 2. Generate the workflow graph


# 3. Start the local server and open the dashboard

# 4. Open http://localhost:8000/Dashboard/dashboard.html


## Tech Stack

| Layer | Tools |
|---|---|
| Data collection | Python, psutil |
| Data format | JSON |
| Graph visualization | Python, Graphviz |
| Dashboard | HTML, CSS, JavaScript, Chart.js |
| Version control | Git, GitHub |

## Skills used

System observability · Data visualization · Front-end tooling ·
Diagnostic automation · Git workflow