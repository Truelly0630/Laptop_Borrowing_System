import sqlite3

from domain.laptop import Laptop
from infrastructure.laptop_repository import LaptopRepository


class SqliteLaptopRepository(LaptopRepository):
    def __init__(self, conn: sqlite3.Connection):
        self._conn = conn

    def get_by_id(self, laptop_id: int) -> Laptop | None:
        cursor = self._conn.execute("SELECT * FROM laptops WHERE id = ?", (laptop_id,))
        row = cursor.fetchone()
        if row is None:
            return None
        return Laptop(
            id=row[0],
            brand=row[1],
            model=row[2],
            serial_number=row[3],
            storage_gb=row[4],
        )

    def get_all(self) -> list[Laptop]:
        cursor = self._conn.execute("SELECT * FROM laptops")
        rows = cursor.fetchall()
        return [
            Laptop(
                id=row[0],
                brand=row[1],
                model=row[2],
                serial_number=row[3],
                storage_gb=row[4],
            )
            for row in rows
        ]

    def add(self, laptop: Laptop) -> None:
        self._conn.execute(
            "INSERT INTO laptops (id, brand, model, serial_number, storage_gb) VALUES (?, ?, ?, ?, ?)",
            (laptop.id, laptop.brand, laptop.model, laptop.serial_number, laptop.storage_gb),
        )
        self._conn.commit()
