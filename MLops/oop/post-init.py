from dataclasses import dataclass, field


@dataclass
class Rectangle:
    width: float
    height: float

    area: float = field(init=False)

    def __post_init__(self):
        self.area = self.width * self.height


rectangle = Rectangle(10, 5)

print(rectangle)