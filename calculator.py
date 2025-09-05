package calculator

class Calculator:
    def perform_calculation(self, var1, var2):
        try:
            return var1 + var2
        except TypeError:
            raise ValueError("Invalid input types for calculation.")