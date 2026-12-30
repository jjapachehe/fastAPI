text: str = "value"
pert: int = 90
temp: float = 37.5
number: int|float = 12
optional: str|None 

optional = "value"
digits: list[int] = [1,2,3,4,5]
table_5: tuple[int, ...] = (5,10,15,20,25)
city_temp: tuple[str, float] = ("City", 20.5)

shipment: dict[str, str | int] = {
    "id": 12701,
    "content": "wooden table",
    "status": "in transit"
}

def root(num: int) -> float:
    return pow(num, .5)

root_25: float = root(25)
