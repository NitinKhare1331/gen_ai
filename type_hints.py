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

# Union & Optional Types (| and None)
user_id: str | int = "user_01"
user_id: str | int = 1
nickname: str | None = None

# Literal
from typing import Literal

def set_priority(level: Literal["low", "medium", "high"]) -> None:
    print(f"Priority set to {level}")

# Any
from typing import Any

raw_webhook_payload: dict[str, Any] = {"event": "signup", "retries": 2}

# Putting it together
from typing import Literal

def build_prompt(
    topic: str,
    tone: Literal["casual", "professional"] = "professional",
    keywords: list[str] | None = None,
) -> str:
    tag_line = f"Include keywords: {', '.join(keywords)}" if keywords else ""
    return f"Write a {tone} summary about {topic}. {tag_line}"

# Just from reading the function signature, VS Code and any teammate immediately know:

# topic is a required string.

# tone only accepts "casual" or "professional", defaulting to "professional".

# keywords is an optional list of strings.

# The function guarantees it returns a str.