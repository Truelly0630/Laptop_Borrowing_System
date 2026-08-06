class Laptop:
    def __init__(
        self,
        id: int,
        brand: str,
        model: str,
        serial_number: str,
        storage_gb: int,
    ) -> None:
        if id < 0:
            raise ValueError("Laptop ID cannot be negative, please enter correct Laptop ID")
        if storage_gb <= 0:
            raise ValueError("Storage cannot be equal or less than zero")
        if not brand or not brand.strip():
            raise ValueError("brand cannot be empty")
        if not model or not model.strip():
            raise ValueError("model cannot be empty")
        if not serial_number or not serial_number.strip():
            raise ValueError("serial_number cannot be empty")

        self.id = id
        self.brand = brand
        self.model = model
        self.serial_number = serial_number
        self.storage_gb = storage_gb
