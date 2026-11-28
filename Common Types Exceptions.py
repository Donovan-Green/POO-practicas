# Common Types Exceptions (ValueError, TypeError, ZeroDivisionError, IndexError, KeyError)

# ValueError
try:
    # convertir texto que no representa un número entero cuando se agrega un texto que no es un numero se genera un ValueError
    numero = int("hola")
except ValueError:
    print("ValueError: el valor ingresado no se puede convertir a entero.")

# TypeError
#  se aplica una operación a un tipo de dato incompatible
try:
    # No se puede sumar directamente un total con un número (Diferente tipo de datos) si agregas un numero a un texto se genera un TypeError
    texto = "Total: " + 23
except TypeError:
    print("TypeError: no se pueden operar estos tipos de datos juntos.")

# ZeroDivisionError 
# se intenta dividir entre cero
try:
    # Dividir un número entre 0 no está permitido cuando se realiza marca un error de tipo ZeroDivisionError
    resultado = 23/ 0
except ZeroDivisionError:
    print("ZeroDivisionError: no es posible dividir entre cero.")

# IndexError 
# se busca una posición que no existe en la lista o tupla por lo tanto se genera un IndexError
try:
    # La lista solo tiene índices 0 y 1
    frutas = ("manzana", "pera")
    print(frutas[4])
except IndexError:
    print("IndexError: el índice está fuera del rango.")

# KeyError
# se intenta leer una clave que no existe en el diccionario se genera un KeyError
try:
    # El diccionario no contiene la clave "Acelerador" por lo que se genera un KeyError
    Carro = {"Motor": "Volante"}
    print(Carro["Acelerador"])
except KeyError:
    print("KeyError: la clave no existe en el diccionario.")