# EJERCICIO 1: Caja del Kiosco

nombre = ""
while not nombre.isalpha():
    nombre = input("Ingrese nombre del cliente (solo letras): ")
    if not nombre.isalpha():
        print("Error: El nombre debe contener solo letras y no estar vacío.")

cant_prod_str = ""
while True:
    cant_prod_str = input("Cantidad de productos: ")
    if cant_prod_str.isdigit() and int(cant_prod_str) > 0:
        break
    print("Error: Ingrese un número entero positivo mayor a 0.")

cant_productos = int(cant_prod_str)
total_sin_desc = 0
total_con_desc = 0.0

for i in range(1, cant_productos + 1):
    precio_str = ""
    while not precio_str.isdigit():
        precio_str = input(f"Producto {i} - Precio: ")
        if not precio_str.isdigit():
            print("Error: Ingrese un precio válido.")
    
    precio = int(precio_str)
    
    desc_opc = ""
    while desc_opc not in ["s", "n"]:
        desc_opc = input("¿Tiene descuento? (S/N): ").lower()
        if desc_opc not in ["s", "n"]:
            print("Error: Responda 's' o 'n'.")
    
    total_sin_desc += precio
    if desc_opc == "s":
        total_con_desc += precio * 0.90
    else:
        total_con_desc += precio

ahorro = total_sin_desc - total_con_desc
promedio = total_con_desc / cant_productos

print("-" * 30)
print(f"Cliente: {nombre}")
print(f"Total sin descuentos: ${total_sin_desc}")
print(f"Total con descuentos: ${total_con_desc:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")

# --------------------------------------------------------------------------------

# EJERCICIO 2: Acceso al Campus y Menú Seguro

USER_OK = "alumno"
PASS_OK = "python123"
intentos = 1
acceso = False

while intentos <= 3 and not acceso:
    print(f"Intento {intentos}/3")
    user_input = input("Usuario: ")
    pass_input = input("Clave: ")
    
    if user_input == USER_OK and pass_input == PASS_OK:
        acceso = True
        print("Acceso concedido.")
    else:
        print("Error: credenciales inválidas.")
        intentos += 1

if not acceso:
    print("Cuenta bloqueada.")
else:
    opcion = ""
    while opcion != "4":
        print("\n--- MENÚ CAMPUS ---")
        print("1) Ver estado de inscripción")
        print("2) Cambiar clave")
        print("3) Mensaje motivacional")
        print("4) Salir")
        
        opcion = input("Opción: ")
        
        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
        elif opcion == "1":
            print("Estado: Inscripto")
        elif opcion == "2":
            nueva = input("Nueva clave: ")
            if len(nueva) < 6:
                print("Error: mínimo 6 caracteres.")
            else:
                confirma = input("Confirme nueva clave: ")
                if nueva == confirma:
                    PASS_OK = nueva
                    print("Clave cambiada con éxito.")
                else:
                    print("Error: las claves no coinciden.")
        elif opcion == "3":
            print("¡El éxito es la suma de pequeños esfuerzos repetidos día tras día!")
        elif opcion != "4":
            print("Error: opción fuera de rango.")

# --------------------------------------------------------------------------------

# EJERCICIO 3: Agenda de Turnos (Sin Listas)

operador = ""
while not operador.isalpha():
    operador = input("Nombre del operador: ")

# Variables para Lunes (4 cupos)
lunes1 = ""; lunes2 = ""; lunes3 = ""; lunes4 = ""
# Variables para Martes (3 cupos)
martes1 = ""; martes2 = ""; martes3 = ""

opcion = ""
while opcion != "5":
    print(f"\nOperador: {operador}")
    print("1. Reservar | 2. Cancelar | 3. Ver Agenda | 4. Resumen | 5. Salir")
    opcion = input("Seleccione: ")
    
    if opcion == "1":
        dia = input("Día (1=Lunes, 2=Martes): ")
        paciente = input("Nombre paciente: ")
        if paciente.isalpha():
            if dia == "1":
                if paciente in [lunes1, lunes2, lunes3, lunes4]:
                    print("Error: Paciente ya tiene turno este día.")
                elif lunes1 == "": lunes1 = paciente
                elif lunes2 == "": lunes2 = paciente
                elif lunes3 == "": lunes3 = paciente
                elif lunes4 == "": lunes4 = paciente
                else: print("Día Lunes lleno.")
            elif dia == "2":
                if paciente in [martes1, martes2, martes3]:
                    print("Error: Paciente ya tiene turno este día.")
                elif martes1 == "": martes1 = paciente
                elif martes2 == "": martes2 = paciente
                elif martes3 == "": martes3 = paciente
                else: print("Día Martes lleno.")
    
    elif opcion == "2":
        dia = input("Día (1=Lunes, 2=Martes): ")
        paciente = input("Nombre a cancelar: ")
        if dia == "1":
            if lunes1 == paciente: lunes1 = ""
            elif lunes2 == paciente: lunes2 = ""
            elif lunes3 == paciente: lunes3 = ""
            elif lunes4 == paciente: lunes4 = ""
            else: print("Paciente no encontrado.")
        elif dia == "2":
            if martes1 == paciente: martes1 = ""
            elif martes2 == paciente: martes2 = ""
            elif martes3 == paciente: martes3 = ""
            else: print("Paciente no encontrado.")

    elif opcion == "3":
        dia = input("Ver día (1=Lunes, 2=Martes): ")
        if dia == "1":
            print(f"1: {lunes1 if lunes1 else '(libre)'}")
            print(f"2: {lunes2 if lunes2 else '(libre)'}")
            print(f"3: {lunes3 if lunes3 else '(libre)'}")
            print(f"4: {lunes4 if lunes4 else '(libre)'}")
        elif dia == "2":
            print(f"1: {martes1 if martes1 else '(libre)'}")
            print(f"2: {martes2 if martes2 else '(libre)'}")
            print(f"3: {martes3 if martes3 else '(libre)'}")

    elif opcion == "4":
        occ_l = (1 if lunes1 else 0) + (1 if lunes2 else 0) + (1 if lunes3 else 0) + (1 if lunes4 else 0)
        occ_m = (1 if martes1 else 0) + (1 if martes2 else 0) + (1 if martes3 else 0)
        print(f"Lunes: {occ_l} ocupados, {4-occ_l} libres.")
        print(f"Martes: {occ_m} ocupados, {3-occ_m} libres.")
        if occ_l > occ_m: print("Día con más turnos: Lunes")
        elif occ_m > occ_l: print("Día con más turnos: Martes")
        else: print("Empate en turnos.")

# --------------------------------------------------------------------------------

# EJERCICIO 4: Escape Room: La Bóveda

agente = ""
while not agente.isalpha():
    agente = input("Nombre del agente: ")

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidos = 0

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    if alarma and tiempo <= 3:
        print("SISTEMA BLOQUEADO POR ALARMA.")
        break
        
    print(f"\n--- ESTADO: E:{energia} T:{tiempo} C:{cerraduras_abiertas} ALARMA:{alarma} ---")
    print("1. Forzar | 2. Hackear | 3. Descansar")
    opc = input("Acción: ")
    
    if opc == "1":
        forzar_seguidos += 1
        energia -= 20
        tiempo -= 2
        if forzar_seguidos >= 3:
            print("¡La cerradura se trabó! Alarma activada.")
            alarma = True
        else:
            if energia < 40:
                print("¡Riesgo de alarma!")
                num = input("Elija 1-3: ")
                if num == "3": alarma = True
            if not alarma:
                cerraduras_abiertas += 1
                print("Cerradura abierta.")
    
    elif opc == "2":
        forzar_seguidos = 0
        energia -= 10
        tiempo -= 3
        print("Hackeando...")
        for _ in range(4):
            codigo_parcial += "A"
            print(f"Progreso: {codigo_parcial}")
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Código descifrado: 1 cerradura abierta.")
            
    elif opc == "3":
        forzar_seguidos = 0
        tiempo -= 1
        descanso = 15
        if alarma:
            energia -= 10
            print("Descanso difícil con alarma activa.")
        energia += descanso
        if energia > 100: energia = 100
        print("Energía recuperada.")
    else:
        print("Opción inválida.")

if cerraduras_abiertas == 3:
    print("¡VICTORIA! Bóveda abierta.")
else:
    print("GAME OVER.")

# --------------------------------------------------------------------------------

# EJERCICIO 5: La Arena del Gladiador

print("--- BIENVENIDO A LA ARENA ---")

# Paso 1: Configuración del Personaje
nombre_g = ""
while True:
    nombre_g = input("Nombre del Gladiador: ")
    if nombre_g.isalpha():
        break
    print("Error: Solo se permiten letras.")

# Paso 2: Inicialización de Estadísticas
hp_g = 100
hp_e = 100
pociones = 3
dmg_pesado_base = 15
dmg_enemigo = 12

print("=== INICIO DEL COMBATE ===")

# Paso 3: El Ciclo de Combate
while hp_g > 0 and hp_e > 0:
    print(f"\n{nombre_g} (HP: {hp_g}) vs Enemigo (HP: {hp_e}) | Pociones: {pociones}")
    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")

    # Validación del Menú
    opcion = ""
    while True:
        opcion = input("Opción: ")
        if opcion.isdigit():
            if opcion in ["1", "2", "3"]:
                break
            else:
                print("Error: Opción fuera de rango (1-3).")
        else:
            print("Error: Ingrese un número válido.")

    # Lógica de las Acciones del Jugador
    if opcion == "1":
        # Acción A: Ataque Pesado
        daño_final = float(dmg_pesado_base)
        if hp_e < 20:
            daño_final = dmg_pesado_base * 1.5
            print("¡GOLPE CRÍTICO!")
        
        hp_e -= int(daño_final)
        print(f"¡Atacaste al enemigo por {daño_final} puntos de daño!")

    elif opcion == "2":
        # Acción B: Ráfaga Veloz
        print(">> ¡Inicias una ráfaga de golpes!")
        for i in range(3):
            hp_e -= 5
            print("> Golpe conectado por 5 de daño")

    elif opcion == "3":
        # Acción C: Curar
        if pociones > 0:
            hp_g += 30
            pociones -= 1
            if hp_g > 100:
                hp_g = 100
            print(f"¡Te has curado! Vida actual: {hp_g}")
        else:
            print("¡No quedan pociones! Pierdes el turno intentando buscar una.")

    # Turno del Enemigo (solo si el enemigo sigue vivo)
    if hp_e > 0:
        hp_g -= dmg_enemigo
        print(f">> ¡El enemigo contraataca por {dmg_enemigo} puntos!")
        print("=== NUEVO TURNO ===")

# Paso 4: Fin del Juego
print("\n" + "="*20)
if hp_g > 0:
    print(f"¡VICTORIA! {nombre_g} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")
print("="*20)