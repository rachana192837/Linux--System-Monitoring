import time
import os

# --- Helper to clear screen ---
def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')


# --- CPU USAGE ---
def get_cpu_usage():
    with open('/proc/stat', 'r') as f:
        line = f.readline()
    parts = [float(x) for x in line.strip().split()[1:]]
    idle1, total1 = parts[3], sum(parts)
    time.sleep(1)
    with open('/proc/stat', 'r') as f:
        line = f.readline()
    parts = [float(x) for x in line.strip().split()[1:]]
    idle2, total2 = parts[3], sum(parts)
    cpu_percent = (1 - (idle2 - idle1) / (total2 - total1)) * 100
    return cpu_percent


# --- MEMORY USAGE ---
def get_memory_usage():
    with open('/proc/meminfo', 'r') as f:
        lines = f.readlines()
    mem_total = float(lines[0].split()[1])
    mem_free = float(lines[1].split()[1])
    mem_available = float(lines[2].split()[1])
    used_mem = mem_total - mem_available
    percent = (used_mem / mem_total) * 100
    return used_mem / 1024, mem_total / 1024, percent  # convert to MB


# --- DISK USAGE ---
def get_disk_usage():
    st = os.statvfs('/')
    total = (st.f_blocks * st.f_frsize) / (1024 ** 3)
    free = (st.f_bfree * st.f_frsize) / (1024 ** 3)
    used = total - free
    percent = (used / total) * 100
    return used, total, percent


# --- NETWORK USAGE ---
def get_network_usage():
    def read_net():
        with open('/proc/net/dev', 'r') as f:
            lines = f.readlines()[2:]  # Skip headers
        recv, sent = 0, 0
        for line in lines:
            data = line.split()
            recv += int(data[1])
            sent += int(data[9])
        return recv, sent

    recv1, sent1 = read_net()
    time.sleep(1)
    recv2, sent2 = read_net()

    down_speed = (recv2 - recv1) / 1024  # KB/s
    up_speed = (sent2 - sent1) / 1024    # KB/s
    return up_speed, down_speed


# --- MAIN FUNCTION ---
def main():
    while True:
        clear_screen()
        print("=" * 40)
        print("  LINUX SYSTEM RESOURCE MONITOR (/proc)")
        print("=" * 40)

        cpu = get_cpu_usage()
        used_mem, total_mem, mem_percent = get_memory_usage()
        used_disk, total_disk, disk_percent = get_disk_usage()
        upload, download = get_network_usage()

        print(f"CPU Usage:        {cpu:.2f}%")
        print(f"Memory Usage:     {used_mem:.2f}MB / {total_mem:.2f}MB ({mem_percent:.2f}%)")
        print(f"Disk Usage:       {used_disk:.2f}GB / {total_disk:.2f}GB ({disk_percent:.2f}%)")
        print(f"Network Speed:    ↑ {upload:.2f} KB/s   ↓ {download:.2f} KB/s")

        print("\nPress Ctrl+C to exit.")
        time.sleep(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting monitor...")
