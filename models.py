"""Contact model for the phone list application."""

from dataclasses import dataclass, asdict


@dataclass
class Contact:
    """Represents a single contact entry."""

    name: str
    phone: str
    email: str = ""

    def __post_init__(self):
        """Validate contact data after initialization."""
        self.name = self.name.strip()
        self.phone = self._clean_phone(self.phone)
        self.email = self.email.strip()

    @staticmethod
    def _clean_phone(phone: str) -> str:
        """Clean phone number, keeping only digits, +, -, (, ) and spaces."""
        return "".join(ch for ch in phone if ch.isdigit() or ch in "+-() ").strip()

    def to_dict(self) -> dict:
        """Convert Contact to dictionary for JSON serialization."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Contact":
        """Create a Contact from a dictionary."""
        return cls(
            name=data.get("name", ""),
            phone=data.get("phone", ""),
            email=data.get("email", ""),
        )

    def __str__(self) -> str:
        """Human-readable string representation."""
        parts = [f"{self.name:20s} | {self.phone:15s}"]
        if self.email:
            parts.append(f" | {self.email}")
        return "".join(parts)

    def matches(self, query: str) -> bool:
        """Check if the contact matches a search query."""
        q = query.lower()
        return q in self.name.lower() or q in self.phone or q in self.email.lower()
