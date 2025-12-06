<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>System Monitoring Tool</title>
</head>
<body>

<h1>🖥️ System Monitoring Tool</h1>

<p>
    A modular <strong>Python CLI application</strong> for real-time system resource monitoring, data logging,
    analytics reporting, and alert notifications.<br>
    Tracks CPU, memory, disk usage, network activity, stores history in SQLite, and provides system performance reports.
</p>

<hr>

<h2>📌 Features</h2>
<ul>
    <li>🔍 Live CPU, Memory, Disk &amp; Network Monitoring</li>
    <li>💾 SQLite Logging for Historical Metrics</li>
    <li>📈 Generate Reports (Avg/Max usage, data transfer)</li>
    <li>🔥 View Top CPU &amp; Memory Consuming Processes</li>
    <li>⚠ Custom Threshold Alerts</li>
    <li>⏱ Custom Interval Monitoring via CLI Arguments</li>
    <li>🔔 Optional Desktop Notifications (plyer)</li>
</ul>

<hr>

<h2>📁 Project Structure</h2>

<pre>
sysmon/
├── sysmon.py                     # CLI entry point
├── monitor/
│   ├── __init__.py
│   ├── system_monitor.py         # Live monitoring + logging + alerts
│   └── process_monitor.py        # Top CPU &amp; Memory processes
├── database/
│   ├── __init__.py
│   ├── db.py                     # SQLite setup + insert operations
│   └── sysmon.db                 # Auto-created DB file
├── reports/
│   ├── __init__.py
│   └── reporter.py               # Analytics + usage reports
├── check_db.py                   # Debug DB contents
├── requirements.txt              # psutil, plyer(optional)
└── README.md
</pre>

<hr>

<h2>⚙ Installation</h2>

<pre><code>git clone &lt;your-repository-url&gt;
cd sysmon
pip install -r requirements.txt
</code></pre>

<hr>

<h2>▶ Usage</h2>

<h3>Start Monitoring (default interval = 1 sec)</h3>
<pre><code>python sysmon.py monitor
</code></pre>

<h3>Custom Interval</h3>
<pre><code>python sysmon.py monitor --interval 5
</code></pre>

<h3>Monitoring With Alerts Enabled</h3>
<pre><code>python sysmon.py monitor --interval 3 --cpu-threshold 75 --memory-threshold 70 --disk-threshold 85
</code></pre>

<h3>Generate System Usage Report (default = 24h)</h3>
<pre><code>python sysmon.py report
</code></pre>

<p>Report for last 12 hours:</p>
<pre><code>python sysmon.py report --last 12
</code></pre>

<hr>

<h2>🔍 View Logged Records (SQLite)</h2>

<pre><code>python check_db.py
</code></pre>

<p>Shows last entries and confirms DB structure.</p>

<hr>

<h2>🧠 Technologies Used</h2>

<table border="1" cellspacing="0" cellpadding="4">
    <tr>
        <th>Component</th>
        <th>Tool</th>
    </tr>
    <tr>
        <td>Language</td>
        <td>Python 3.x</td>
    </tr>
    <tr>
        <td>Monitoring</td>
        <td>psutil</td>
    </tr>
    <tr>
        <td>Database</td>
        <td>SQLite (built-in)</td>
    </tr>
    <tr>
        <td>CLI Interface</td>
        <td>argparse</td>
    </tr>
    <tr>
        <td>Notifications</td>
        <td>plyer (optional)</td>
    </tr>
</table>

<hr>

<h2>🔮 Future Improvements</h2>
<ul>
    <li>Web Dashboard (Flask/React)</li>
    <li>Graphical Visualization of Trends</li>
    <li>Remote Multi-System Monitoring Panel</li>
    <li>Email/SMS Alert Integration</li>
    <li>Background Daemon Mode</li>
</ul>

<hr>

<h2>📌 Summary</h2>

<ul>
    <li>✔ Real-time performance monitoring</li>
    <li>✔ SQLite logging + history reporting</li>
    <li>✔ Alert system for resource overload</li>
    <li>✔ Top processes inspection</li>
    <li>✔ Modular and scalable architecture</li>
</ul>

<p>
    A fast, lightweight monitoring tool for developers, sysadmins, and performance analysis workflows.
</p>

</body>
</html>
