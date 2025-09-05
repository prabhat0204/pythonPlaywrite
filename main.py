package main

import asyncio
from calculator import Calculator

async def main():
    variable1 = 10
    variable2 = 5
    calculator = Calculator()
    try:
        if isinstance(variable1, (int, float)) and isinstance(variable2, (int, float)):
            result = calculator.calculate(variable1, variable2)
            print(f"Result: {result}")
        else:
            raise ValueError("Both variables must be numbers.")
    except Exception as e:
        print(f"Error: {e}")

asyncio.run(main())