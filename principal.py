from usuario import Usuario
from calculadora import Calculadora
from numeros import Numero

usuario1 = Usuario("kevin", "1093297760")
numero1 = Numero(4)
numero2 = Numero(3)


calculadora1 = Calculadora(numero1, numero2)


suma = calculadora1.resultado_suma
resta = calculadora1.resultado_resta
multiplicacion = calculadora1.resultado_multiplicacion
division = calculadora1.resultado_division

fecha_actual = calculadora1.get_fecha()
nueva_fecha = calculadora1.set_fecha('20/02/2026')


print(usuario1.mostrar_info())
print(calculadora1.mostrar_info())
print(f"Fecha de la calculadora (antes): {fecha_actual}")
print(f"Fecha de la calculadora (después): {nueva_fecha}")
