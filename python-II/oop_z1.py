# modul za rad sa datumom i vremenom
from datetime import datetime

# Definicija klase Autobus
class Autobus:
    # Konstruktor klase - poziva se kada kreiramo novu instancu autobusa
    def __init__(self, bus_number, max_passengers):
        # Spremamo broj autobusa
        self.bus_number = bus_number
        # Na početku nema putnika u autobusu
        self.passengers = 0
        # Spremamo maksimalni broj putnika
        self.max_passengers = max_passengers
        # Broj dostupnih mjesta na početku je jednak maksimalnom broju
        self.available = max_passengers
    
    # Metoda za ukrcavanje putnika
    def pick(self, passengers):
        # Dobivamo trenutno vrijeme u formatu: 2023-10-09 22:04:36
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Provjeravamo možemo li ukrcati sve putnike
        if passengers <= self.available:
            # Ako ima dovoljno mjesta, ukrcavamo sve putnike
            self.passengers += passengers  # Dodajemo putnike
            self.available -= passengers   # Smanjujemo broj dostupnih mjesta
            # Ispisujemo poruku da su svi putnici ušli
            print(f"{current_time} INFO: {passengers} passengers entered the bus.")
        else:
            # Ako nema dovoljno mjesta za sve putnike
            # Ukrcavamo samo onoliko koliko može stati
            entered = self.available  # Broj putnika koji mogu ući je jednak broju dostupnih mjesta
            self.passengers += entered  # Dodajemo putnike koji su ušli
            self.available = 0  # Nema više dostupnih mjesta
            # Ispisujemo prvu poruku - koliko ih je ušlo
            print(f"{current_time} INFO: Only {entered} passengers entered the bus.")
            # Ispisujemo drugu poruku - upozorenje da nema više mjesta
            print(f"{current_time} WARNING: no available seats in the bus.")
    
    # Metoda za iskrcavanje putnika
    def drop(self, passengers):
        # Dobivamo trenutno vrijeme u formatu: 2023-10-09 22:19:57
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # Smanjujemo broj putnika u autobusu
        self.passengers -= passengers
        # Povećavamo broj dostupnih mjesta
        self.available += passengers
        # Ispisujemo poruku da su putnici izašli
        print(f"{current_time} INFO: {passengers} passengers left the bus.")
    
    # Metoda koja daje pregled informacija o autobusu
    def get_status(self):
        print(f"Bus number: {self.bus_number}")
        print(f"Number of available seats: {self.available}")
        print(f"Number of passengers in the bus: {self.passengers}")
        print(f"Maximum number of seats: {self.max_passengers}")
    
    # Metoda koja se poziva kada koristimo print() na objektu
    def __str__(self):
        return f"Bus number: {self.bus_number}, available seats: {self.available}"


# TEST

print("TEST 1: Kreiranje autobusa broj 438 sa 54 mjesta")
# Kreiramo autobus broj 438 sa maksimalno 60 mjesta
autobus = Autobus(438, 54)
print(autobus)
print("-" * 60)


print("TEST 2: Ukrcavanje 24 putnika")
autobus.pick(24)
print(autobus)
print("-" * 60)


print("TEST 3: Prikaz detaljnog statusa autobusa")
autobus.get_status()
print("-" * 60)


print("TEST 4: Iskrcavanje 10 putnika")
autobus.drop(10)
print(autobus)
print("-" * 60)


print("TEST 5: Ukrcavanje točno maksimalnog broja putnika")
autobus.pick(40)
print(autobus)
print("-" * 60)


print("TEST 6: Iskrcavanje 20 putnika")
autobus.drop(20)
print(autobus)
print("-" * 60)


print("TEST 7: Pokušaj ukrcavanja više putnika nego što ima mjesta")
autobus.pick(50)
print(autobus)
print("-" * 60)


print("TEST 8: Završni status autobusa")
autobus.get_status()
print("-" * 60)
