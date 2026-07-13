"""JSON file storage for contacts."""

import json
import os
from typing import List

from .models import Contact

DEFAULT_FILE = "contacts.json"


class ContactStorage:
    """Handles reading and writing contacts from a JSON file."""

    def __init__(self, filepath: str = DEFAULT_FILE):
        self.filepath = filepath

    def load(self) -> List[Contact]:
        """Load contacts from the JSON file. Returns an empty list if file doesn't exist."""
        if not os.path.exists(self.filepath):
            return []

        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
            if not isinstance(data, list):
                return []
            return [Contact.from_dict(item) for item in data if isinstance(item, dict)]
        except (json.JSONDecodeError, IOError) as e:
            print(f"\u26a0\ufe0f  Warning: Could not read {self.filepath}: {e}")
            return []

    def save(self, contacts: List[Contact]) -> bool:
        """Save a list of contacts to the JSON file."""
        try:
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump(
                    [c.to_dict() for c in contacts],
                    f,
                    indent=2,
                    ensure_ascii=False,
                )
            return True
        except IOError as e:
            print(f"\u274c Error saving contacts: {e}")
            return False
