from functools import wraps

def input_error(func):
    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError:
            return "Contact not found."
        except IndexError:
            return "Enter the argument for the command."

    return inner

@input_error
def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone

    return "Contact added."

@input_error
def change_contact(args, contacts):
    name, new_phone = args

    if name not in contacts:
        raise KeyError
    
    contacts[name] = new_phone
    return "Contact updated."

@input_error
def show_phone(args, contacts):
    name = args[0]
    
    if name not in contacts:
        raise KeyError
    
    return contacts[name]

@input_error
def show_all(contacts):
    if not contacts:
        return "No contacts found."
    
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())