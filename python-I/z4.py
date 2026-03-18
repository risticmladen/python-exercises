def parse_vlan_passing(vlan_line):
    vlan_passing_list = []
    # Ukloni "VLAN Passing:" i razdvoji po zarezima
    vlan_parts = vlan_line.split(':', 1)[1].strip().split(',')

    for part in vlan_parts:
        part = part.strip()
        if '-' in part:
            # Raspon VLAN-ova, npr. 280-282
            start, end = part.split('-')
            start, end = int(start), int(end)
            vlan_passing_list.extend(range(start, end + 1))
        else:
            # Pojedinačni VLAN broj
            vlan_passing_list.append(int(part))
    return vlan_passing_list


def parse_hp_interface_file(source_file):
    interface_details = {
        'current_state': '',
        'line_protocol': '',
        'description': '',
        'mac': '',
        'vlan_passing': []
    }

    with open(source_file, 'r') as file:
        lines = file.readlines()

    for line in lines:
        line = line.strip()
        if line.startswith('Current state'):
            interface_details['current_state'] = line.split(':', 1)[1].strip()
        elif line.startswith('Line protocol'):
            interface_details['line_protocol'] = line.split(':', 1)[1].strip()
        elif line.startswith('Description'):
            interface_details['description'] = line.split(':', 1)[1].strip()
        elif line.startswith('MAC address'):
            interface_details['mac'] = line.split(':', 1)[1].strip()
        elif line.startswith('VLAN Passing'):
            interface_details['vlan_passing'] = parse_vlan_passing(line)

    return interface_details


source_file = 'hp_display_interface_int_name.txt'
interface_details = parse_hp_interface_file(source_file)

print("#" * 50)

print("VLAN Passing list:", interface_details['vlan_passing'])

print("#" * 50)

print("Interface details dict:")
print(interface_details)
print("#" * 50)