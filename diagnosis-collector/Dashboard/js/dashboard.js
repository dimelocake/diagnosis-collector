// Path to latest diagnostic JSON
const DIAGNOSTIC_PATH = "../Diagnosis%20Collector/output/";
const GRAPH_PATH = "../Visualizer/output/";

async function loadLatestDiagnostic() {
    const index = await fetch(DIAGNOSTIC_PATH + "index.json").then(r => r.json());
    const res = await fetch(DIAGNOSTIC_PATH + index.latest);
    return res.json();
}

async function loadLatestGraph() {
    const index = await fetch(GRAPH_PATH + "index.json").then(r => r.json());
    return GRAPH_PATH + index.latest;
}

function buildDoughnut(id, value, color) {
    return new Chart(document.getElementById(id), {
        type: "doughnut",
        data: {
            datasets: [{
                data: [value, 100 - value],
                        backgroundColor: [color, "#12122a"],
                        borderWidth: 0,
                        circumference: 270,
                        rotation: 225
            }]
        },
        options: {
                    cutout: "75%",
                    plugins: {
                        legend: { display: false },
                        tooltip: { enabled: false }
                    }
        }
    });
}

function getRowClass(mem) {
    if (mem >= 10) return "high-mem";
    if (mem >= 5) return "med-mem";
    return "";
}

async function init() {
    const data = await loadLatestDiagnostic();

    // Header
    document.getElementById("timestamp").textContent =
        `Diagnostic captured at ${data.timestamp}`;

    // Summary cards
    document.getElementById("cpu-value").innerHTML =
        `${data.cpu.cpu_percent}<span>%</span>`;
    document.getElementById("ram-used").innerHTML =
        `${data.memory.used_gb}<span> GB</span>`;
    document.getElementById("ram-available").innerHTML =
        `${data.memory.available_gb}<span> GB</span>`;
    document.getElementById("ram-percent").innerHTML =
        `${data.memory.percent_used}<span>%</span>`;

    // Doughnut charts
    buildDoughnut("cpu-chart", data.cpu.cpu_percent, "#6655ff");
    buildDoughnut("ram-chart", data.memory.percent_used, "#ff5577");

    // Process table — rows built dynamically from JSON array
    const tbody = document.getElementById("process-table-body");
    data.processes.forEach(proc => {
        const tr = document.createElement("tr");
        tr.className = getRowClass(proc.memory_percent);
        tr.innerHTML = `
            <td>${proc.name}</td>
            <td>${proc.pid}</td>
            <td>${proc.memory_percent}%</td>
            <td>${proc.cpu_percent}%</td>
            <td><span class="status-badge">${proc.status}</span></td>
        `;
        tbody.appendChild(tr);
    });

    // Workflow graph
    const graphSrc = await loadLatestGraph();
    if (graphSrc) {
        document.getElementById("workflow-graph").src = graphSrc;
    }
}

        init();