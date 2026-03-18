# Učitavanje sadržaja filea
with open('hp_display_interface_brief.txt', 'r') as file:
    content = file.read()

# Parsiranje sadržaja i pronalaženje portova u Bridge mode-u
lines = content.split('\n')

# Pronaći dio sa "Brief information on interfaces in bridge mode:"
bridge_mode_start = None
for i, line in enumerate(lines):
    if 'Brief information on interfaces in bridge mode:' in line:
        bridge_mode_start = i
        break

# Grupe portova po tipu
bagg_ports = []
fge_ports = []
ge_ports = []
xge_ports = []

# Parsiranje portova iz bridge mode sekcije
if bridge_mode_start:
    for line in lines[bridge_mode_start:]:
        # Preskočiti prazne linije i header linije
        if not line.strip() or 'Interface' in line or 'Link:' in line or 'Speed:' in line or 'Duplex:' in line or 'Type:' in line:
            continue
        
        # Prekinuti na kraju sekcije
        if line.strip().startswith('<'):
            break
        
        # Parsirati interface name (prva kolona)
        parts = line.split()
        if len(parts) > 0:
            interface = parts[0]
            
            # Grupirati portove po tipu
            if interface.startswith('BAGG'):
                bagg_ports.append(interface)
            elif interface.startswith('FGE'):
                fge_ports.append(interface)
            elif interface.startswith('GE'):
                ge_ports.append(interface)
            elif interface.startswith('XGE'):
                xge_ports.append(interface)

# Kreirati listu interface_list
interface_list = [bagg_ports, fge_ports, ge_ports, xge_ports]

# Ispisati svaki element liste interface_list
print("BAGG portovi:")
print(interface_list[0])
print("-" * 50)

print("FGE portovi:")
print(interface_list[1])
print("-" * 50)

print("GE portovi:")
print(interface_list[2])
print("-" * 50)

print("XGE portovi:")
print(interface_list[3])
print("-" * 50)