# Custom Exception
class AgeTooSmallError(Exception):
    """Error que ocurre cuando la edad ingresada es menor al mínimo permitido."""

    def __init__(self, age, threshold=18):
        self.age = age
        self.threshold = threshold
        message = f"Age {age} is below the allowed threshold of {threshold}."
        super().__init__(message)


class AgeTooLargeError(Exception):
    """Error que ocurre cuando la edad ingresada supera el máximo permitido."""

    def __init__(self, age, threshold=120):
        self.age = age
        self.threshold = threshold
        message = f"Age {age} is above the allowed threshold of {threshold}."
        super().__init__(message)


def check_age(age):
    """Verifica que la edad esté dentro del rango permitido y lanza un error si no es así."""
    if age < 18:
        raise AgeTooSmallError(age)
    elif age > 120:
        raise AgeTooLargeError(age)
    print("Acces granted")


# Example usage
try:
    # Solicitamos la edad y la convertimos a entero para poder validarla
    age = int(input("Enter your age: "))
    check_age(age)
except AgeTooSmallError as err:
    print(f"Custom exception caught: {err}")
except AgeTooLargeError as err:
    print(f"Custom exception caught: {err}")
except ValueError:
    # Se ejecuta si el usuario escribe texto o un valor que no es un número entero
    print("Invalid input: Please enter a valid integer.")
finally:
    # Este bloque siempre se ejecuta al terminar el proceso
    print("Code processing finished!")