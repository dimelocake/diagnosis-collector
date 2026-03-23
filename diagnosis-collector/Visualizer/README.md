# Workflow Visualizer

Reads the most recent diagnostic timestamp from the Diagnosis Collector
and renders a directed graph showing how processes relate to system resources.
Processes are grouped by application name and color-coded by memory usage so that
heavier consumers appear darker, making system load visible at a glance.

## Why it exists

Raw JSON is useful but not necessarily the best to read quickly. This tool
transforms diagnostic data into a simpler visual map that can be read in seconds:
which processes are running, how many instances exist, and how hard each one
is hitting memory, all in one PNG.

## How to run

Run the Diagnosis Collector first, then:
```bash
python3 visualizer.py
```

The visualizer automatically finds the most recent diagnostic file, no need to specify a filename.

## Output

A PNG graph saved to `output/` with the diagnostic timestamp in the filename.
Processes sharing an application name are grouped into labeled clusters.

## Tech

- **Python 3** — core language
- **Graphviz + graphviz** — graph rendering engine and Python wrapper
- **glob** — automatic discovery of latest diagnostic file
- **collections.defaultdict** — clean process grouping by application name

## Part of

Personal project for portfolio.