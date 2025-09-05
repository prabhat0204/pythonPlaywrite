package calculator

class Calculator:
    def perform_calculation(self, var1, var2):
        if not isinstance(var1, (int, float)) or not isinstance(var2, (int, float)):
            raise TypeError("Both var1 and var2 must be numbers.")
        return var1 + var2, var1 - var2, var1 * var2, var1 / var2 if var2 != 0 else ValueError("Cannot divide by zero.")