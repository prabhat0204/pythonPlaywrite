package main

import asyncio
from calculator import Calculator

async def main():
    variable1 = 10
    variable2 = 5
    calculator = Calculator()
    try:
        result = await calculator.calculate(variable1, variable2)
        print(f"The result of the calculation is: {result}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    asyncio.run(main())