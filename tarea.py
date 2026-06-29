# 1. Calculadora de IVA
precio = 100.50
iva = 21
monto_iva = precio * iva / 100
precio_final = precio + monto_iva

print("Precio:", precio)
print("IVA:", monto_iva)
print("Total:", precio_final)


# 2. Conversor de Edad a Días
nombre = "Carlos"
edad = 20
dias = edad * 365

print(f"Hola {nombre}, has vivido aproximadamente {dias} días")


# 3. Intercambio de Valores
a = 5
b = 10

print("Antes:", a, b)

temporal = a
a = b
b = temporal

print("Después:", a, b)


# 4. Formateador de Direcciones
calle = "Calle Duarte"
numero = 25
ciudad = "Bonao"
codigo_postal = "42000"

direccion = f"""
{calle} #{numero}
{ciudad}
Código Postal: {codigo_postal}
"""

print(direccion)


# 5. Calculadora de Promedio Simple
nota1 = 85
nota2 = 90
nota3 = 78

promedio = (nota1 + nota2 + nota3) / 3

print("Promedio:", round(promedio, 2))


# 6. Control de Acceso por Edad
edad = 30

if edad < 18:
    print("Acceso denegado")
elif edad <= 65:
    print("Acceso permitido")
else:
    print("Acceso preferencial para adultos mayores")


# 7. Clasificador de Números
numero = 8

if numero > 0 and numero % 2 == 0:
    print("Positivo y Par")
elif numero > 0 and numero % 2 != 0:
    print("Positivo e Impar")
elif numero < 0:
    print("Negativo")
else:
    print("Cero")


# 8. Simulador de Semáforo
color_semaforo = "Verde"

if color_semaforo == "Verde":
    print("Avanzar")
elif color_semaforo == "Amarillo":
    print("Frenar con precaución")
elif color_semaforo == "Rojo":
    print("Detenerse")
else:
    print("Semáforo averiado")


# 9. Cálculo de Descuentos
compra = 150

if compra > 100:
    total = compra - (compra * 0.15)
else:
    total = compra

print("Total a pagar:", total)


# 10. Año Bisiesto
anio = 2024

if (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0):
    print("Es bisiesto")
else:
    print("No es bisiesto")


# 11. Calculadora Aritmética
num1 = 10
num2 = 5
operador = "+"

match operador:
    case "+":
        print(num1 + num2)
    case "-":
        print(num1 - num2)
    case "*":
        print(num1 * num2)
    case "/":
        print(num1 / num2)
    case _:
        print("Operador no válido")


# 12. Días de la Semana
dia = 3

match dia:
    case 1:
        print("Lunes")
    case 2:
        print("Martes")
    case 3:
        print("Miércoles")
    case 4:
        print("Jueves")
    case 5:
        print("Viernes")
    case 6:
        print("Sábado")
    case 7:
        print("Domingo")
    case _:
        print("Número fuera de rango")


# 13. Conversor de Temperatura
temperatura_celsius = 25
escala = "F"

match escala:
    case "C":
        print(temperatura_celsius)
    case "F":
        print((temperatura_celsius * 9 / 5) + 32)
    case "K":
        print(temperatura_celsius + 273.15)
    case _:
        print("Escala no válida")


# 14. Tipo de Archivo
extension = "jpg"

match extension:
    case "jpg" | "png" | "jpeg":
        print("Imagen")
    case "mp3" | "wav":
        print("Audio")
    case "pdf" | "docx" | "txt":
        print("Documento de texto")
    case _:
        print("Desconocido")


# 15. Conversor de Calificaciones
nota = 4

match nota:
    case 1 | 2:
        print("Insuficiente")
    case 3:
        print("Suficiente")
    case 4:
        print("Notable")
    case 5:
        print("Sobresaliente")
    case _:
        print("Nota no válida")


# 16. Función de Saludo
def saludar_usuario(nombre, hora_dia):
    if hora_dia == "mañana":
        return f"¡Buenos días, {nombre}!"
    elif hora_dia == "tarde":
        return f"¡Buenas tardes, {nombre}!"
    elif hora_dia == "noche":
        return f"¡Buenas noches, {nombre}!"
    else:
        return f"Hola, {nombre}!"

print(saludar_usuario("Carlos", "mañana"))


# 17. Conversión USD a EUR
def convertir_usd_a_eur(cantidad_usd, tasa_cambio):
    return cantidad_usd * tasa_cambio

print(convertir_usd_a_eur(100, 0.92))


# 18. Área de Triángulo
def calcular_area_triangulo(base, altura):
    return (base * altura) / 2

print(calcular_area_triangulo(10, 5))


# 19. Máximo de Tres Números
def mayor_de_tres(n1, n2, n3):
    if n1 >= n2 and n1 >= n3:
        return n1
    elif n2 >= n1 and n2 >= n3:
        return n2
    else:
        return n3

print(mayor_de_tres(8, 15, 3))


# 20. Verificar Contraseña
def validar_longitud_password(password):
    return len(password) >= 8

print(validar_longitud_password("clave123"))


# 21. Sistema de Calificación Escolar
def clasificar_nota(nota):
    if nota < 60:
        return "Reprobado"
    elif nota <= 89:
        return "Aprobado"
    else:
        return "Excelente"

print(clasificar_nota(95))


# 22. Calculadora de IMC
def calcular_imc(peso, estatura):
    imc = peso / (estatura ** 2)

    if imc < 18.5:
        return "Bajo peso"
    elif imc < 25:
        return "Peso normal"
    else:
        return "Sobrepeso"

print(calcular_imc(70, 1.75))


# 23. Validador de Triángulos
def validar_triangulo(l1, l2, l3):
    if l1 + l2 > l3 and l1 + l3 > l2 and l2 + l3 > l1:
        if l1 == l2 == l3:
            return "Equilátero"
        elif l1 == l2 or l1 == l3 or l2 == l3:
            return "Isósceles"
        else:
            return "Escaleno"
    else:
        return "No forma un triángulo"

print(validar_triangulo(5, 5, 8))


# 24. Tarifas de Estacionamiento
def calcular_estacionamiento(horas):
    if horas <= 2:
        return horas * 2.00
    else:
        return (2 * 2.00) + ((horas - 2) * 1.50)

print(calcular_estacionamiento(5))


# 25. Cajero Automático
saldo_cuenta = 500

def retirar_dinero(monto):
    global saldo_cuenta

    if monto > saldo_cuenta:
        print("Error: saldo insuficiente")
    elif monto % 10 != 0:
        print("Error: el monto debe ser múltiplo de 10")
    else:
        saldo_cuenta -= monto
        print("Retiro exitoso")
        print("Nuevo saldo:", saldo_cuenta)

retirar_dinero(100)


# 26. Números Primos del 1 al 10
def verificar_primo(numero):
    match numero:
        case 2 | 3 | 5 | 7:
            return "Primo"
        case 1 | 4 | 6 | 8 | 9 | 10:
            return "Compuesto"
        case _:
            return "Número fuera de rango"

print(verificar_primo(7))


# 27. Tarifas de Envío
def calcular_envio(peso, zona):
    match zona:
        case "Norte":
            if peso <= 5:
                return peso * 3
            else:
                return peso * 2.5
        case "Sur":
            if peso <= 5:
                return peso * 4
            else:
                return peso * 3.5
        case "Centro":
            if peso <= 5:
                return peso * 2
            else:
                return peso * 1.8
        case _:
            return "Zona no válida"

print(calcular_envio(6, "Norte"))


# 28. Piedra, Papel o Tijera
jugador1 = "Piedra"
jugador2 = "Tijera"

if jugador1 == jugador2:
    print("Empate")
elif jugador1 == "Piedra":
    if jugador2 == "Tijera":
        print("Gana jugador 1")
    else:
        print("Gana jugador 2")
elif jugador1 == "Papel":
    if jugador2 == "Piedra":
        print("Gana jugador 1")
    else:
        print("Gana jugador 2")
elif jugador1 == "Tijera":
    if jugador2 == "Papel":
        print("Gana jugador 1")
    else:
        print("Gana jugador 2")


# 29. Impuestos Progresivos
def calcular_salario_neto(salario):
    if salario < 1500:
        impuesto = 0
    elif salario <= 3000:
        impuesto = (salario - 1500) * 0.10
    else:
        impuesto = (salario - 3000) * 0.20

    return salario - impuesto

print(calcular_salario_neto(3500))


# 30. Evaluador de Desempeño
ventas_mes = 60
asistencia_perfecta = True

if ventas_mes > 50 and asistencia_perfecta:
    print("Bono Premium")
elif ventas_mes > 50 or asistencia_perfecta:
    print("Bono Estándar")
else:
    print("No recibe bono")