# Ejercicio 1 - Crear un programa que imprima por pantalla el mensaje: “Hola Mundo!”

print("Hola Mundo!")

# Ejercicio 2 - Crear un programa que pida al usuario su nombre e imprima por pantalla un saludo usando el nombre ingresado. Por ejemplo: si el usuario ingresa “Marcos”, el programa debe imprimir por pantalla “Hola Marcos!”. Consejo: esto será más sencillo si utilizas print(f…) para realizar la impresión por pantalla. 

nombre = input("Ingresá tu nombre: ")
print(f"Hola {nombre}!")

# Ejercicio 3 - Crear un programa que pida al usuario su nombre, apellido, edad y lugar de residencia e imprima por pantalla una oración con los datos ingresados. Por ejemplo: si el usuario ingresa “Marcos”, “Pérez”, “30” y “Argentina”, el programa debe imprimir “Soy Marcos Pérez, tengo 30 años y vivo en Argentina”. Consejo: esto será más sencillo si utilizas print(f…) para realizar la impresión por pantalla.

nombre = input("Ingresá tu nombre: ")
apellido = input("Ingresá tu apellido: ")
edad = input("Ingresá tu edad: ")
residencia = input("Ingresá tu lugar de residencia: ")
print(f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {residencia}")

# Ejercicio - 4 Crear un programa que pida al usuario el radio de un círculo e imprima por pantalla su área y su perímetro.

pi = 3.141516
radio = input("Ingresá el radio de tu círculo: ")
area = pi * float(radio)**2
print(f"El área de tu círculo es {area}.")

# Ejercicio 5 - Crear un programa que pida al usuario una cantidad de segundos e imprima por pantalla a cuántas horas equivale. 

segundos = input("Ingresá la cantidad de segundos que quieras pasar a horas: ")
minutos = int(segundos) / 60
horas =  minutos / 60
print(f"{segundos} segundos equivalen a {horas} horas.")

# Ejercicio 6 - Crear un programa que pida al usuario un número e imprima por pantalla la tabla de multiplicar de dicho número. 

numero = int(input("Ingresá el número del que quieras ver su tabla de multiplicar: "))
print(f"{numero} x 1 = {numero * 1}")
print(f"{numero} x 2 = {numero * 2}")
print(f"{numero} x 3 = {numero * 3}")
print(f"{numero} x 4 = {numero * 4}")
print(f"{numero} x 5 = {numero * 5}")
print(f"{numero} x 6 = {numero * 6}")
print(f"{numero} x 7 = {numero * 7}")
print(f"{numero} x 8 = {numero * 8}")
print(f"{numero} x 9 = {numero * 9}")
print(f"{numero} x 10 = {numero * 10}")

# Ejercicio 7 - Crear un programa que pida al usuario dos números enteros distintos del 0 y muestre por pantalla el resultado de sumarlos, dividirlos, multiplicarlos y restarlos. 

numero1 = int(input("Ingresá un número distinto a 0: "))
numero2 = int(input("Ingresá otro número distinto a 0: "))
print(f"La suma de ambos da {numero1 + numero2}")
print(f"La división de ambos da {numero1 / numero2}")
print(f"La multiplicación de ambos da {numero1 * numero2}")
print(f"La resta de ambos da {numero1 - numero2}")

# Ejercicio 8 - Crear un programa que pida al usuario su altura y su peso e imprima por pantalla su índice de masa corporal. Tener en cuenta que el índice de masa corporal se calcula del siguiente modo: 𝐼𝑀𝐶 = 𝑝𝑒𝑠𝑜 𝑒𝑛 𝑘𝑔 /(𝑎𝑙𝑡𝑢𝑟𝑎 𝑒𝑛 𝑚)2

altura = float(input("Ingresá tu altura en metros: "))
peso = float(input("Ingresá tu peso en kilos: "))
print(f"Tu índice de masa corporal es {peso / altura**2}")

# Ejercicio 9 - Crear un programa que pida al usuario una temperatura en grados Celsius e imprima por pantalla su equivalente en grados Fahrenheit. Tener en cuenta la siguiente equivalencia: 𝑇𝑒𝑚𝑝𝑒𝑟𝑎𝑡𝑢𝑟𝑎 𝑒𝑛 𝐹𝑎ℎ𝑟𝑒𝑛ℎ𝑒𝑖𝑡 =9/5.𝑇𝑒𝑚𝑝𝑒𝑟𝑎𝑡𝑢𝑟𝑎 𝑒𝑛 𝐶𝑒𝑙𝑠𝑖𝑢𝑠 + 32

celsius = float(input("Ingresá la temperatura en Celcius: "))
fahrenheit = (9/5) * celsius + 32
print(f"{celsius}ºC equivalen a {fahrenheit}ºF")

# Ejercicio 10 - Crear un programa que pida al usuario 3 números e imprima por pantalla el promedio de dichos números.

num1 = int(input("Ingresá el primer número: "))
num2 = int(input("Ingresá el segundo número: "))
num3 = int(input("Ingresá el tercer número: "))
promedio = (num1 + num2 + num3) / 3
print(f"El promedio de los números ingresados es {promedio}.")