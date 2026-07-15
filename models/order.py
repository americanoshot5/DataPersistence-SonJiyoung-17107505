from dataclasses import dataclass


@dataclass
class Order:
    order_no: str
    sample_id: str
    customer_name: str
    quantity: int
    status: str = "RESERVED"  # RESERVED | REJECTED | PRODUCING | CONFIRMED | RELEASE
    created_at: str = ""
