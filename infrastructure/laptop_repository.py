from abc import ABC, abstractmethod

from domain.laptop import Laptop


class LaptopRepository(ABC):

    @abstractmethod
    def get_by_id(self, laptop_id: int) -> Laptop | None:
        """Returns the laptop with the id provided, or None if it doesn't exist."""
        ...

    @abstractmethod
    def get_all(self) -> list[Laptop]:
        """Returns a list of all laptops. Empty list if there are none."""
        ...

    @abstractmethod
    def add(self, laptop: Laptop) -> None:
        """Persists a new laptop."""
        ...
