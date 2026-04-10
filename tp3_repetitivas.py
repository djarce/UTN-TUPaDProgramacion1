# Ejercicio 1 - Caja del kiosco

nombre = input("Ingresá el nombre del cliente: ")

while nombre == "" or nombre.isalpha() == False:
    nombre = input("Error. Ingresá un nombre válido: ")

cantidad_productos = input("Ingresá la cantidad de productos a comprar: ")

while cantidad_productos.isdigit() == False or int(cantidad_productos) <= 0:
    cantidad_productos = input("Error. Ingresá una cantidad válida: ")

cantidad_productos = int(cantidad_productos)

total_sin_descuentos = 0
total_con_descuentos = 0

for i in range(cantidad_productos):
    precio = input(f"Ingresá el precio del producto {i + 1}: ")

    while precio.isdigit() == False:
        precio = input(f"Error. Ingresá un precio válido para el producto {i + 1}: ")

    precio = int(precio)

    descuento = input(f"¿El producto {i + 1} tiene descuento? (S/N): ").lower()

    while descuento != "s" and descuento != "n":
        descuento = input(f"Error. Ingresá S o N para el producto {i + 1}: ").lower()

    total_sin_descuentos += precio

    if descuento == "s":
        precio_con_descuento = precio - (precio * 0.10)
        total_con_descuentos += precio_con_descuento
    else:
        total_con_descuentos += precio

ahorro_total = total_sin_descuentos - total_con_descuentos
promedio_por_producto = total_con_descuentos / cantidad_productos

print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {cantidad_productos}")
print(f"Total sin descuentos: ${total_sin_descuentos}")
print(f"Total con descuentos: ${total_con_descuentos:.2f}")
print(f"Ahorro total: ${ahorro_total:.2f}")
print(f"Promedio por producto: ${promedio_por_producto:.2f}")

# Ejercicio 2 - Acceso al campus y menú seguro

USUARIO_CORRECTO = "alumno"
CLAVE_CORRECTA = "python123"

intentos = 1
acceso_concedido = False

while intentos <= 3 and acceso_concedido == False:
    usuario = input(f"Intento {intentos}/3 - Usuario: ")
    clave = input("Clave: ")

    if usuario == USUARIO_CORRECTO and clave == CLAVE_CORRECTA:
        print("Acceso concedido.")
        acceso_concedido = True
    else:
        print("Error: credenciales inválidas.")
        intentos += 1

if acceso_concedido == False:
    print("Cuenta bloqueada")
else:
    opcion = ""

    while opcion != "4":
        print("1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
        opcion = input("Opción: ")

        while opcion.isdigit() == False:
            opcion = input("Error: ingrese un número válido. Opción: ")

        while int(opcion) < 1 or int(opcion) > 4:
            opcion = input("Error: opción fuera de rango. Opción: ")

            while opcion.isdigit() == False:
                opcion = input("Error: ingrese un número válido. Opción: ")

        if opcion == "1":
            print("Inscripto")

        elif opcion == "2":
            nueva_clave = input("Nueva clave: ")

            while len(nueva_clave) < 6:
                nueva_clave = input("Error: mínimo 6 caracteres. Nueva clave: ")

            confirmacion = input("Confirmá la nueva clave: ")

            while nueva_clave != confirmacion:
                confirmacion = input("Error: las claves no coinciden. Confirmá nuevamente: ")

            CLAVE_CORRECTA = nueva_clave
            print("Clave cambiada correctamente")

        elif opcion == "3":
            print("Pasito a pasito se llega lejitos")

        elif opcion == "4":
            print("Sesión finalizada")

# Ejercicio 3 - Agenda de turnos con nombres

operador = input("Ingresá el nombre del operador: ")

while operador == "" or operador.isalpha() == False:
    operador = input("Error. Ingresá un nombre válido: ")

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

opcion = ""

while opcion != "5":
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion = input("Ingresá una opción: ")

    while opcion.isdigit() == False or int(opcion) < 1 or int(opcion) > 5:
        opcion = input("Error. Ingresá una opción válida: ")

    if opcion == "1":
        dia = input("Ingresá el día (1=Lunes, 2=Martes): ")

        while dia.isdigit() == False or (dia != "1" and dia != "2"):
            dia = input("Error. Ingresá 1 para Lunes o 2 para Martes: ")

        paciente = input("Ingresá el nombre del paciente: ")

        while paciente == "" or paciente.isalpha() == False:
            paciente = input("Error. Ingresá un nombre válido: ")

        if dia == "1":
            if lunes1 == paciente or lunes2 == paciente or lunes3 == paciente or lunes4 == paciente:
                print("Ese paciente ya tiene turno en Lunes")
            elif lunes1 == "":
                lunes1 = paciente
                print("Turno reservado en Lunes")
            elif lunes2 == "":
                lunes2 = paciente
                print("Turno reservado en Lunes")
            elif lunes3 == "":
                lunes3 = paciente
                print("Turno reservado en Lunes")
            elif lunes4 == "":
                lunes4 = paciente
                print("Turno reservado en Lunes")
            else:
                print("No hay turnos disponibles en Lunes")

        else:
            if martes1 == paciente or martes2 == paciente or martes3 == paciente:
                print("Ese paciente ya tiene turno en Martes")
            elif martes1 == "":
                martes1 = paciente
                print("Turno reservado en Martes")
            elif martes2 == "":
                martes2 = paciente
                print("Turno reservado en Martes")
            elif martes3 == "":
                martes3 = paciente
                print("Turno reservado en Martes")
            else:
                print("No hay turnos disponibles en Martes")

    elif opcion == "2":
        dia = input("Ingresá el día (1=Lunes, 2=Martes): ")

        while dia.isdigit() == False or (dia != "1" and dia != "2"):
            dia = input("Error. Ingresá 1 para Lunes o 2 para Martes: ")

        paciente = input("Ingresá el nombre del paciente: ")

        while paciente == "" or paciente.isalpha() == False:
            paciente = input("Error. Ingresá un nombre válido: ")

        if dia == "1":
            if lunes1 == paciente:
                lunes1 = ""
                print("Turno cancelado en Lunes")
            elif lunes2 == paciente:
                lunes2 = ""
                print("Turno cancelado en Lunes")
            elif lunes3 == paciente:
                lunes3 = ""
                print("Turno cancelado en Lunes")
            elif lunes4 == paciente:
                lunes4 = ""
                print("Turno cancelado en Lunes")
            else:
                print("Ese paciente no tiene turno en Lunes")

        else:
            if martes1 == paciente:
                martes1 = ""
                print("Turno cancelado en Martes")
            elif martes2 == paciente:
                martes2 = ""
                print("Turno cancelado en Martes")
            elif martes3 == paciente:
                martes3 = ""
                print("Turno cancelado en Martes")
            else:
                print("Ese paciente no tiene turno en Martes")

    elif opcion == "3":
        dia = input("Ingresá el día (1=Lunes, 2=Martes): ")

        while dia.isdigit() == False or (dia != "1" and dia != "2"):
            dia = input("Error. Ingresá 1 para Lunes o 2 para Martes: ")

        if dia == "1":
            print("Agenda del Lunes")

            if lunes1 == "":
                print("Turno 1: (libre)")
            else:
                print(f"Turno 1: {lunes1}")

            if lunes2 == "":
                print("Turno 2: (libre)")
            else:
                print(f"Turno 2: {lunes2}")

            if lunes3 == "":
                print("Turno 3: (libre)")
            else:
                print(f"Turno 3: {lunes3}")

            if lunes4 == "":
                print("Turno 4: (libre)")
            else:
                print(f"Turno 4: {lunes4}")

        else:
            print("Agenda del Martes")

            if martes1 == "":
                print("Turno 1: (libre)")
            else:
                print(f"Turno 1: {martes1}")

            if martes2 == "":
                print("Turno 2: (libre)")
            else:
                print(f"Turno 2: {martes2}")

            if martes3 == "":
                print("Turno 3: (libre)")
            else:
                print(f"Turno 3: {martes3}")

    elif opcion == "4":
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "":
            ocupados_lunes += 1
        if lunes2 != "":
            ocupados_lunes += 1
        if lunes3 != "":
            ocupados_lunes += 1
        if lunes4 != "":
            ocupados_lunes += 1

        if martes1 != "":
            ocupados_martes += 1
        if martes2 != "":
            ocupados_martes += 1
        if martes3 != "":
            ocupados_martes += 1

        disponibles_lunes = 4 - ocupados_lunes
        disponibles_martes = 3 - ocupados_martes

        print("Resumen general")
        print(f"Lunes - Ocupados: {ocupados_lunes} - Disponibles: {disponibles_lunes}")
        print(f"Martes - Ocupados: {ocupados_martes} - Disponibles: {disponibles_martes}")

        if ocupados_lunes > ocupados_martes:
            print("El día con más turnos es Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("El día con más turnos es Martes")
        else:
            print("Hay empate entre Lunes y Martes")

    else:
        print("Sistema cerrado")

# Ejercicio 4 - Escape room: la bóveda

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0
bloqueo = False

agente = input("Ingresá el nombre del agente: ")

while agente == "" or agente.isalpha() == False:
    agente = input("Error. Ingresá un nombre válido: ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and bloqueo == False:
    print(f"Energía: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}")
    print(f"Alarma: {alarma}")
    print("1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    opcion = input("Ingresá una opción: ")

    while opcion.isdigit() == False or int(opcion) < 1 or int(opcion) > 3:
        opcion = input("Error. Ingresá una opción válida: ")

    if opcion == "1":
        forzar_seguidas += 1

        energia -= 20
        tiempo -= 2

        if forzar_seguidas == 3:
            alarma = True
            print("La cerradura se trabó. Se activó la alarma.")
            forzar_seguidas = 0

        else:
            if energia < 40:
                riesgo = input("Riesgo de alarma. Elegí un número del 1 al 3: ")

                while riesgo.isdigit() == False or int(riesgo) < 1 or int(riesgo) > 3:
                    riesgo = input("Error. Elegí un número del 1 al 3: ")

                if riesgo == "3":
                    alarma = True
                    print("Se activó la alarma.")

            if alarma == False:
                cerraduras_abiertas += 1
                print("Abriste una cerradura.")

    elif opcion == "2":
        forzar_seguidas = 0
        energia -= 10
        tiempo -= 3

        for i in range(4):
            codigo_parcial += "A"
            print(f"Progreso de hackeo: paso {i + 1}/4 - Código parcial: {codigo_parcial}")

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("El hackeo abrió una cerradura automáticamente.")

    elif opcion == "3":
        forzar_seguidas = 0
        energia += 15

        if energia > 100:
            energia = 100

        tiempo -= 1

        if alarma == True:
            energia -= 10

        print("Descansaste.")

    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        bloqueo = True

if cerraduras_abiertas == 3:
    print("Victoria. Abriste la bóveda.")
elif bloqueo == True:
    print("Derrota. El sistema se bloqueó por la alarma.")
else:
    print("Derrota. Te quedaste sin energía o sin tiempo.")

# Ejercicio 5 - Escape room: la arena del gladiador

nombre = input("Nombre del gladiador: ")

while nombre == "" or nombre.isalpha() == False:
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del gladiador: ")

vida_gladiador = 100
vida_oponente = 100
pociones = 3
danio_pesado = 15
danio_oponente = 12
turno_gladiador = True
combate_activo = True

print("--- BIENVENIDO A LA ARENA ---")
print("=== INICIO DEL COMBATE ===")

while vida_gladiador > 0 and vida_oponente > 0 and combate_activo == True:

    if turno_gladiador == True:
        print(f"{nombre} (HP: {vida_gladiador}) vs Oponente (HP: {vida_oponente}) | Pociones: {pociones}")
        print("Elige acción:")
        print("1. Ataque pesado")
        print("2. Ráfaga veloz")
        print("3. Curar")

        opcion = input("Opción: ")

        while opcion.isdigit() == False:
            print("Error: Ingrese un número válido.")
            opcion = input("Opción: ")

        while int(opcion) < 1 or int(opcion) > 3:
            print("Error: Ingrese una opción entre 1 y 3.")
            opcion = input("Opción: ")

            while opcion.isdigit() == False:
                print("Error: Ingrese un número válido.")
                opcion = input("Opción: ")

        if opcion == "1":
            if vida_oponente < 20:
                danio_final = danio_pesado * 1.5
            else:
                danio_final = danio_pesado

            vida_oponente -= danio_final
            print(f"¡Atacaste al oponente por {danio_final} puntos de daño!")

        elif opcion == "2":
            print(">> ¡Inicias una ráfaga de golpes!")

            for i in range(3):
                vida_oponente -= 5
                print("> Golpe conectado por 5 de daño")

        elif opcion == "3":
            if pociones > 0:
                vida_gladiador += 30
                pociones -= 1

                if vida_gladiador > 100:
                    vida_gladiador = 100

                print("¡Usaste una poción y recuperaste 30 puntos de vida!")
            else:
                print("¡No quedan pociones!")

        turno_gladiador = False

    else:
        if vida_oponente > 0:
            vida_gladiador -= danio_oponente
            print(f"¡El oponente te atacó por {danio_oponente} puntos de daño!")

        turno_gladiador = True

        if vida_gladiador > 0 and vida_oponente > 0:
            print("=== NUEVO TURNO ===")

if vida_gladiador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")


