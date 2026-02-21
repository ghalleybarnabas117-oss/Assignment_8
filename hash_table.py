class Contact:
    '''
    Contact class to represent a contact with a name and number.
    Attributes:
        name (str): The name of the contact.
        number (str): The phone number of the contact.
    '''
    
    pass # Delete this line when implementing the class

    def __init__(self, name, number):
        self.name = name
        self.number = number

    def __str__(self):
        return f"{self.name}: {self.number}"

class Node:
    '''
    Node class to represent a single entry in the hash table.
    Attributes:
        key (str): The key (name) of the contact.
        value (Contact): The value (Contact object) associated with the key.
        next (Node): Pointer to the next node in case of a collision.
    '''
   
    pass # Delete this line when implementing the class
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None

class HashTable:
    '''
    HashTable class to represent a hash table for storing contacts.
    Attributes:
        size (int): The size of the hash table.
        data (list): The underlying array to store linked lists for collision handling.
    Methods:
        hash_function(key): Converts a string key into an array index.
        insert(key, value): Inserts a new contact into the hash table.
        search(key): Searches for a contact by name.
        print_table(): Prints the structure of the hash table.
    '''
    
    pass # Delete this line when implementing the class
    def __init__(self, size):
        self.size = size
        self.data = [None] * size

    def hash_function(self, key):
        # Simple hash: sum ASCII values of characters
        return sum(ord(char) for char in key) % self.size

    def insert(self, key, number):
        index = self.hash_function(key)
        new_contact = Contact(key, number)

        current = self.data[index]

        # If empty, insert directly
        if current is None:
            self.data[index] = Node(key, new_contact)
            return

        # Traverse linked list to update or append
        prev = None
        while current:
            if current.key == key:
                # Update existing contact
                current.value.number = number
                return
            prev = current
            current = current.next

        # Add new node at end (collision handling)
        prev.next = Node(key, new_contact)

    def search(self, key):
        index = self.hash_function(key)
        current = self.data[index]

        while current:
            if current.key == key:
                return current.value
            current = current.next

        return None

    def print_table(self):
        for i in range(self.size):
            print(f"Index {i}: - hash_table.py:92", end=" ")

            current = self.data[i]

            if current is None:
                print("Empty - hash_table.py:97")
            else:
                while current:
                    print(f"{current.value} - hash_table.py:100", end=" ")
                    current = current.next
                print()



# Test your hash table implementation here.  

# TESTING

table = HashTable(10)
table.print_table()

print("\nAdding values... - hash_table.py:113")
table.insert("John", "909-876-1234")
table.insert("Rebecca", "111-555-0002")

table.print_table()

contact = table.search("John")
print("\nSearch result: - hash_table.py:120", contact)

# Collision test
table.insert("Amy", "111-222-3333")
table.insert("May", "222-333-1111")
table.print_table()

# Duplicate key update
table.insert("Rebecca", "999-444-9999")
table.print_table()

# Not found
print("\nSearch Chris: - hash_table.py:132", table.search("Chris"))