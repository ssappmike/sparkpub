"""
📞 Phone List Manager — CLI Application

A simple phone book to add, search, update, and delete contacts.
Data is persisted in a JSON file (contacts.json by default).
"""

import sys
from .phone_list import PhoneList
from .storage import ContactStorage


def clear_screen():
    """Clear the terminal screen."""
    import os
    os.system("cls" if os.name == "nt" else "clear")


def print_header(title: str):
    """Print a styled header."""
    width = 60
    print()
    print("=" * width)
    print(f"  {title:^56s}")
    print("=" * width)


def print_contacts(contacts, title: str = "Contacts"):
    """Display a list of contacts in a formatted table."""
    print_header(title)
    if not contacts:
        print("  No contacts found.")
        return

    print(f"  {'#':<4s} {'Name':20s} {'Phone':15s} {'Email':20s}")
    print("  " + "-" * 61)
    for i, c in enumerate(contacts, 1):
        print(f"  {i:<4d} {c.name:20s} {c.phone:15s} {c.email:20s}")
    print()


def show_menu() -> str:
    """Display the main menu and return the user's choice."""
    print_header("Phone List Manager")
    print("  1.  View all contacts")
    print("  2.  Add a contact")
    print("  3.  Search contacts")
    print("  4.  Update a contact")
    print("  5.  Delete a contact")
    print("  6.  Clear all contacts")
    print("  0.  Exit")
    print("=" * 60)
    return input("  Enter your choice: ").strip()


def do_view(pl: PhoneList):
    """Display all contacts."""
    print_contacts(pl.all(), "All Contacts")
    input("  Press Enter to continue...")


def do_add(pl: PhoneList):
    """Add a new contact."""
    print_header("Add a Contact")
    name = input("  Name  : ").strip()
    if not name:
        print("  Name cannot be empty!")
        input("  Press Enter to continue...")
        return

    phone = input("  Phone : ").strip()
    if not phone:
        print("  Phone cannot be empty!")
        input("  Press Enter to continue...")
        return

    email = input("  Email : ").strip()

    contact = pl.add(name, phone, email)
    print(f"  Contact added: {contact}")
    input("  Press Enter to continue...")


def do_search(pl: PhoneList):
    """Search for contacts."""
    print_header("Search Contacts")
    query = input("  Search term: ").strip()
    if not query:
        print("  No search term entered.")
        input("  Press Enter to continue...")
        return

    results = pl.find(query)
    print_contacts(results, f'Results for "{query}"')
    input("  Press Enter to continue...")


def do_update(pl: PhoneList):
    """Update an existing contact."""
    print_contacts(pl.all(), "Select a Contact to Update")
    if not pl.count():
        input("  Press Enter to continue...")
        return

    try:
        idx = int(input("  Enter the # of the contact to update: ").strip()) - 1
        contact = pl.all()[idx]
    except (ValueError, IndexError):
        print("  Invalid selection!")
        input("  Press Enter to continue...")
        return

    print(f"\n  Editing: {contact}")
    print("  (Press Enter to keep the current value)")

    name = input(f"  Name  [{contact.name}]: ").strip()
    name = name or contact.name

    phone = input(f"  Phone [{contact.phone}]: ").strip()
    phone = phone or contact.phone

    email = input(f"  Email [{contact.email}]: ").strip()
    email = email or contact.email

    updated = pl.update(idx, name, phone, email)
    if updated:
        print(f"  Contact updated: {updated}")
    else:
        print("  Failed to update contact.")
    input("  Press Enter to continue...")


def do_delete(pl: PhoneList):
    """Delete a contact."""
    print_contacts(pl.all(), "Select a Contact to Delete")
    if not pl.count():
        input("  Press Enter to continue...")
        return

    try:
        idx = int(input("  Enter the # of the contact to delete: ").strip()) - 1
        removed = pl.delete(idx)
    except (ValueError, IndexError):
        print("  Invalid selection!")
        input("  Press Enter to continue...")
        return

    if removed:
        print(f"  Deleted: {removed}")
    else:
        print("  Failed to delete contact.")
    input("  Press Enter to continue...")


def do_clear(pl: PhoneList):
    """Clear all contacts (with confirmation)."""
    print_header("Clear All Contacts")
    confirm = input("  Are you sure? (yes/no): ").strip().lower()
    if confirm in ("yes", "y"):
        pl.clear()
        print("  All contacts cleared.")
    else:
        print("  Cancelled.")
    input("  Press Enter to continue...")


def main():
    """Main application loop."""
    storage = ContactStorage()
    pl = PhoneList(storage)

    while True:
        clear_screen()
        choice = show_menu()

        if choice == "1":
            do_view(pl)
        elif choice == "2":
            do_add(pl)
        elif choice == "3":
            do_search(pl)
        elif choice == "4":
            do_update(pl)
        elif choice == "5":
            do_delete(pl)
        elif choice == "6":
            do_clear(pl)
        elif choice == "0":
            print("\n  Goodbye!\n")
            sys.exit(0)
        else:
            print("  Invalid option. Please try again.")
            input("  Press Enter to continue...")


if __name__ == "__main__":
    main()
