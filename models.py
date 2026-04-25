from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Order:
    id: int
    user_id: int
    total_amount: float
    status: str # "pending", "paid", "shipped"



@dataclass
class User:
    id: int
    email: str
    is_active: bool






    orders: Optional[List[Order]] = None