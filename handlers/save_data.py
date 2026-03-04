import pickle

def save_data(book, filename="addressbook.pkl"):
    """Saves the address book data to a file using pickle."""
    try:
        with open(filename, "wb") as file:
            pickle.dump(book, file)
    except Exception as e:
        print(f"Error saving data: {e}")