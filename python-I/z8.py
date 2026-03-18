import json

interface_ip_map = {}
current_interface = None

with open('cisco_show_run.txt', 'r') as file:
    for line in file:
        line = line.rstrip()

        # Pronađi početak nove sekcije interface-a
        if line.startswith('interface '):
            current_interface = line.split(' ', 1)[1].strip()
            continue

        # Ako smo u sekciji interface-a i linija sadrži IP adresu
        if current_interface and line.strip().startswith('ip address '):
            parts = line.strip().split()
            # IF: ip address, IP, maska
            if len(parts) >= 4:
                ip_with_mask = parts[2] + ' ' + parts[3]
                interface_ip_map[current_interface] = ip_with_mask

print(json.dumps(interface_ip_map, indent=4))
