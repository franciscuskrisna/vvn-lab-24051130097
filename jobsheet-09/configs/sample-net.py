import time

def counters():
    result = {}
    with open("/proc/net/dev") as f:
        for line in f.readlines()[2:]:
            iface, data = line.split(":", 1)
            fields = data.split()
            result[iface.strip()] = (int(fields[0]), int(fields[8]))
    return result

start = counters()
time.sleep(10)
end = counters()

for iface in sorted(end):
    if iface in start:
        rx = (end[iface][0] - start[iface][0]) * 8 / 10 / 1_000_000
        tx = (end[iface][1] - start[iface][1]) * 8 / 10 / 1_000_000
        print(f"{iface}: RX {rx:.3f} Mbps, TX {tx:.3f} Mbps")
