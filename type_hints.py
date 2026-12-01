# Primitives
user_name: str = "Nithin"
age: int = 25
price: float = 19.99
is_active: bool = True

# Collections
skills: list[str] = ["React", "Next.js", "Python"]
scores: dict[str, int] = {"math": 95, "code": 100}
coordinates: tuple[float, float] = (26.84, 80.94)  # Fixed-length array

# Function Type Hints
def calculate_total(price: float, tax_rate: float = 0.18) -> float:
    return price + (price*tax_rate)

total:float = calculate_total(100)
print("The total is " + str(total))