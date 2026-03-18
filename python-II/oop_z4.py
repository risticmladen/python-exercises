import json
from datetime import datetime


class Stack:
    def __init__(self):
        self._items = []

    def is_empty(self):
        # Returns True ako je stack prazan, False ako je obrnuto
        return len(self._items) == 0

    def push(self, item):
        # dodaj element na vrh stack
        if type(item) in (int, str, bool):
            self._items.append(item)
        else:
            print(f"Type {type(item).__name__} cannot be added to stack!")

    def pop(self):
        # Removes and returns the element from the top of the stack
        if not self.is_empty():
            return self._items.pop()
        return None

    def peek(self):
        # Returns element from the top without removing it
        if not self.is_empty():
            return self._items[-1]
        return None

    def size(self):
        # Vrati broj svih elenata u stack-u
        return len(self._items)

    def display(self):
        # Isprintaj sve unose
        print(self._items)

    def store_to_json(self):
        # Spremi stack u JSON sa formatom YYYY-MM-DD__H-M-S
        timestamp = datetime.now().strftime("%Y-%m-%d__%H-%M-%S")
        filename = f"{timestamp}__stack.json"

        data = {"stack_items": self._items}

        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)


# Create a stack
stack = Stack()

# Add some elements
stack.push(33)
stack.push("mladen")
stack.push(True)
stack.push(11)

# Display the stack
stack.display()

# Generate JSON file
stack.store_to_json()
