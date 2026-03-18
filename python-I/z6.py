def extract_ports_simple(source_file):
    ports_lines = []
    with open(source_file, 'r') as file:
        lines = file.readlines()

    reading_ports = False

    for line in lines:
        stripped = line.lstrip()
        if stripped == '':
            continue

        # Ako linija počinje s brojem, počinjemo čitati portove
        if stripped[0].isdigit():
            ports_lines.append(stripped)
            reading_ports = True
        # Ako linija počinje prazninama i već čitamo portove, nastavljamo
        elif reading_ports and (line.startswith(' ') or line.startswith('\t')):
            ports_lines.append(stripped)
        else:
            # Ako linija ne zadovoljava uvjete, prestajemo čitati portove
            if reading_ports:
                break

    if not ports_lines:
        print("Nema linija koje počinju s brojem.")
        return []

    # Spojimo sve linije u jedan string
    all_ports_str = ' '.join(ports_lines)

    # Iz prve linije uzmemo portove od četvrtog dijela nadalje
    first_line_parts = ports_lines[0].split(None, 3)
    if len(first_line_parts) < 4:
        print("Ne mogu pronaći portove u prvoj liniji.")
        return []

    ports_str = first_line_parts[3]

    # Dodajemo nastavke linija (ako ih ima)
    if len(ports_lines) > 1:
        for continuation_line in ports_lines[1:]:
            ports_str += ' ' + continuation_line

    # Razdvojimo portove po zarezima i očistimo razmake
    ports = [p.strip() for p in ports_str.split(',') if p.strip()]

    return ports


# Primjer korištenja
source_file = 'cisco_show_vlan_name_vln.txt'
ports = extract_ports_simple(source_file)

print("Lista portova:")
print(ports)
