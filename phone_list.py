"""Core phone list management logic."""

from typing import List, Optional

from .models import Contact
from .storage import ContactStorage


class PhoneList:
    """Manages a collection of contacts with CRUD operations."""

    def __init__(self, storage: Optional[ContactStorage] = None):
        self.storage = storage or ContactStorage()
        self.contacts: List[Contact] = self.storage.load()

    def all(self) -> List[Contact]:
        """Return all contacts."""
        return self.contacts

    def count(self) -> int:
        """Return the number of contacts."""
        return len(self.contacts)

    def find(self, query: str) -> List[Contact]:
        """Search contacts by name, phone, or email (case-insensitive)."""
        return [c for c in self.contacts if c.matches(query)]

    def add(self, name: str, phone: str, email: str = "") -> Contact:
        """Add a new contact. Returns the created Contact."""
        contact = Contact(name=name, phone=phone, email=email)
        self.contacts.append(contact)
        self._persist()
        return contact

    def update(self, index: int, name: str, phone: str, email: str = "") -> Optional[Contact]:
        """Update a contact at the given index. Returns the updated Contact or None."""
        if not 0 <= index < len(self.contacts):
            return None

        self.contacts[index] = Contact(name=name, phone=phone, email=email)
        self._persist()
        return self.contacts[index]

    def delete(self, index: int) -> Optional[Contact]:
        """Delete a contact at the given index. Returns the removed Contact or None."""
        if not 0 <= index < len(self.contacts):
            return None

        removed = self.contacts.pop(index)
        self._persist()
        return removed

    def clear(self) -> None:
        """Remove all contacts."""
        self.contacts.clear()
        self._persist()

    def _persist(self) -> None:
        """Persist current contacts to storage."""
        self.storage.save(self.contacts)
