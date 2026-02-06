
def kalkulator(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            return "Error: Tidak bisa dibagi 0"
        return a / b
    else:
        return "Operator tidak dikenali"
