def switcher_parser(source_file):
    stacked_switches = {}
    current_switch = None
    switch_data = {}

    keys = [
        'Base Ethernet MAC Address',
        'Motherboard Assembly Number',
        'Motherboard Serial Number',
        'Model Revision Number',
        'Motherboard Revision Number',
        'Model Number',
        'System Serial Number'
    ]

    with open(source_file, 'r') as file:
        for line in file:
            line = line.rstrip()

            # provjera: linija mora biti "Switch" + broj (npr. "Switch 01" ili "Switch 1")
            if line.startswith("Switch "):
                parts = line.split()
                if len(parts) == 2 and parts[1].isdigit():
                    # Spremi switch ako postoji
                    if current_switch is not None and switch_data:
                        stacked_switches[current_switch] = switch_data

                    # Postavi novi ključ
                    num = parts[1].zfill(2)
                    current_switch = f"Switch-{num}"
                    switch_data = {}
                    continue

            # Ako smo unutar switch bloka, tražimo podatke
            if current_switch:
                for key in keys:
                    if line.startswith(key):
                        parts = line.split(":", 1)
                        if len(parts) == 2:
                            switch_data[key] = parts[1].strip()
                        break

        # Spremi zadnji switch nakon završetka petlje
        if current_switch is not None and switch_data:
            stacked_switches[current_switch] = switch_data

    return stacked_switches


# Primjer korištenja
source_file = 'cisco_show_version.txt'
switches = switcher_parser(source_file)

for sw, data in sorted(switches.items()):
    print(sw)
    print(data)
    print('-' * 50)
