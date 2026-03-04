import pickle
from address_book import AddressBook

def load_data(filename="addressbook.pkl"):
    """Loads the address book data from a file using pickle."""
    try:
        with open(filename, "rb") as file:
            book = pickle.load(file)
            if isinstance(book, AddressBook):
                return book
            else:
                print("Error: Loaded data is not an AddressBook instance.")
                return AddressBook()
    except FileNotFoundError:
        print("No existing data found. Starting with an empty address book.")
        return AddressBook()