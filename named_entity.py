from abc import ABC, abstractmethod


class NamedEntity(ABC):
    """Base class for objects that have a user-visible name."""

    def set_name(self, name: str) -> None:
        """Validate and store a non-empty name after trimming surrounding spaces."""
        cleaned_name = name.strip()
        if not cleaned_name:
            raise ValueError("Name cannot be empty.")
        self._name = cleaned_name

    @property
    def name(self) -> str:
        """Return this entity's display name."""
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        """Set the display name using the shared name validation."""
        self.set_name(value)

    @property
    def normalized_name(self) -> str:
        """Return the name in normalized form for case-insensitive comparison."""
        return self._name.casefold()

    @abstractmethod
    def format_for_display(self) -> str:
        """Return a display representation of the object."""
