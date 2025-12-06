import psutil

def get_top_cpu_processes(n=5):
    """
    Returns top `n` processes sorted by CPU usage.
    Each item: (pid, name, cpu_percent)
    """
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    processes.sort(key=lambda x: x['cpu_percent'], reverse=True)
    return processes[:n]


def get_top_memory_processes(n=5):
    """
    Returns top `n` processes sorted by memory usage.
    Each item: (pid, name, memory_percent)
    """
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'memory_percent']):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    processes.sort(key=lambda x: x['memory_percent'], reverse=True)
    return processes[:n]
