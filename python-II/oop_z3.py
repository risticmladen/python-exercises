class Queue:
    # Konstruktor klase - kreira prazan red sa maksimalnim brojem elemenata
    def __init__(self, max_elements=10):
        # Lista koja čuva elemente reda
        self.elements = []
        # Maksimalni broj elemenata u redu (defaultno 10)
        self.max_elements = max_elements
        # Dozvoljeni tipovi podataka u redu
        self.allowed_types = (int, dict, str, bool)

    # Metoda provjerava je li red prazan
    def is_empty(self):
        # Vraća True ako nema elemenata, False ako ima
        return len(self.elements) == 0

    # Metoda provjerava je li red pun
    def is_full(self):
        # Vraća True ako je dosegnut maksimalni broj elemenata
        return len(self.elements) >= self.max_elements

    # Metoda dodaje novi element na kraj reda
    def enqueue(self, element):
        # Provjeravamo je li tip elementa dozvoljen
        if not isinstance(element, self.allowed_types):
            # Ako tip nije dozvoljen, ispisujemo poruku
            element_type = type(element).__name__
            print(f"Type {element_type} is not supported in this queue.")
            return

        # Provjeravamo je li red pun
        if self.is_full():
            # Ako je red pun, ispisujemo poruku
            print(f"Max number of elements in queue reached ({self.max_elements}).")  # noqa: E501
            return

        # Dodajemo element na kraj liste (kraj reda)
        self.elements.append(element)

    # Metoda skida element s početka reda
    def dequeue(self):
        # Provjeravamo je li red prazan
        if self.is_empty():
            return None

        # Skidamo i vraćamo prvi element (indeks 0)
        return self.elements.pop(0)

    # Metoda skida više elemenata s početka reda
    def bulk_dequeue(self, count):
        # Lista za spremanje skinutih elemenata
        dequeued_elements = []

        # Skidamo onoliko elemenata koliko je zadano ili koliko ih ima
        for i in range(count):
            # Ako je red prazan, prekidamo petlju
            if self.is_empty():
                break
            # Skidamo element i dodajemo ga u listu
            dequeued_elements.append(self.dequeue())

        # Vraćamo listu skinutih elemenata
        return dequeued_elements

    # Metoda vraća ukupan broj elemenata u redu
    def size(self):
        return len(self.elements)

    # Metoda ispisuje sve elemente reda
    def display(self):
        print(f"Queue: {self.elements}")


print("-" * 60)
print("TEST 1: Kreiranje praznog reda sa defaultnim max_elements=10")

queue = Queue()
print(f"Je li red prazan? {queue.is_empty()}")
print(f"Je li red pun? {queue.is_full()}")
print(f"Veličina reda: {queue.size()}")
queue.display()
print("-" * 60)
print()

print("TEST 2: Dodavanje dozvoljenih tipova elemenata")
queue.enqueue(42)  # integer
queue.enqueue("Hello")  # string
queue.enqueue({"key": "value"})  # dictionary
queue.enqueue(True)  # boolean
queue.enqueue(100)  # integer
queue.display()
print(f"Veličina reda: {queue.size()}")
print("-" * 60)
print()

print("TEST 3: Pokušaj dodavanja nedozvoljenog tipa (float)")
queue.enqueue(3.14)  # float - nije dozvoljen
queue.display()
print("-" * 60)
print()

print("TEST 4: Pokušaj dodavanja nedozvoljenog tipa (list)")
queue.enqueue([1, 2, 3])  # list - nije dozvoljen
queue.display()
print("-" * 60)
print()

print("TEST 5: Skidanje jednog elementa sa dequeue")
removed = queue.dequeue()
print(f"Skinuti element: {removed}")
queue.display()
print(f"Veličina reda: {queue.size()}")
print("-" * 60)
print()

print("TEST 6: Bulk dequeue - skidanje 2 elementa")
removed_bulk = queue.bulk_dequeue(2)
print(f"Skinuti elementi: {removed_bulk}")
queue.display()
print(f"Veličina reda: {queue.size()}")
print("-" * 60)
print()

print("TEST 7: Punjenje reda do maksimuma")
for i in range(10):
    queue.enqueue(i)
queue.display()
print(f"Je li red pun? {queue.is_full()}")
print(f"Veličina reda: {queue.size()}")
print("-" * 60)
print()

print("TEST 8: Pokušaj dodavanja elementa u pun red")
queue.enqueue(999)
queue.display()
print("-" * 60)
print()

print("TEST 9: Kreiranje reda sa custom max_elements=5")
small_queue = Queue(max_elements=5)
for i in range(7):
    print(f"Dodavanje elementa {i}:")
    small_queue.enqueue(i)
small_queue.display()
print("-" * 60)
print()

print("TEST 10: Bulk dequeue svih elemenata")
all_elements = small_queue.bulk_dequeue(10)
print(f"Skinuti elementi: {all_elements}")
small_queue.display()
print(f"Je li red prazan? {small_queue.is_empty()}")
