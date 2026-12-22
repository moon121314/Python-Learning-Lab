class Calculator:
    def calculate(self) -> int:
        return 100


class AdvancedCalculator(Calculator):
    def calculate(self) -> int:
        return 200


def process(calculator):
    print(calculator.calculate() + 50)


process(Calculator())
process(AdvancedCalculator())