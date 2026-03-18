source_file = 'cisco_show_int_description.txt'
interfaces = []

with open(source_file, 'r') as file:
    lines = file.readlines()

# Preskačemo prva dva reda (naslovi)
for line in lines[2:]:
    parts = line.strip().split()
    if len(parts) < 3:
        continue  # preskoči prazne ili neispravne linije

    interface = parts[0]
    status = parts[1]
    protocol = parts[2]
    description = ' '.join(parts[3:]) if len(parts) > 3 else ''

    interface_dict = {
        'interface': interface,
        'status': status,
        'protocol': protocol,
        'description': description
    }
    interfaces.append(interface_dict)

for interface in interfaces:
    print(interface)
