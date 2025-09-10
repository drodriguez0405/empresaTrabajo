ids = [1, 2, 3]
nombres = ["Douglas Polo", "Breyner Hernandez", "Carlos Franco"]
correos = ["douglas@empresa.com", "breyner@empresa.com", "carlos@empresa.com"]
telefonos = ["123456789", "987654321", "555666777"]
valores_hora = [25000, 30000, 20000]
horas = [8, 8, 6]
cargos = ["Desarrollador", "Gerente", "Diseñador"]

while True:
    print("\n=== SISTEMA DE EMPLEADOS ===")
    print("1. Agregar empleado")
    print("2. Ver todos los empleados")
    print("3. Ver total de la nómina")
    print("4. Eliminar empleado por ID")
    print("5. Salir")
    
    opcion = input("Seleccione una opción: ")
    
    # Opción 1: Agregar empleado
    if opcion == "1":
        print("\n--- AGREGAR EMPLEADO ---")
        try:
            nuevo_id = int(input("ID: "))
            # Verificar si el ID ya existe
            if nuevo_id in ids:
                print("Error: Ya existe un empleado con ese ID")
            else:
                nuevo_nombre = input("Nombre: ")
                nuevo_correo = input("Correo: ")
                nuevo_telefono = input("Teléfono: ")
                nuevo_valor_hora = float(input("Valor por hora: "))
                nuevas_horas = float(input("Número de horas: "))
                nuevo_cargo = input("Cargo: ")
                
                # Agregar a las listas
                ids.append(nuevo_id)
                nombres.append(nuevo_nombre)
                correos.append(nuevo_correo)
                telefonos.append(nuevo_telefono)
                valores_hora.append(nuevo_valor_hora)
                horas.append(nuevas_horas)
                cargos.append(nuevo_cargo)
                
                print("Empleado agregado exitosamente")
        except:
            print("Error: Ingrese valores válidos")
    
    # Opción 2: Ver todos los empleados
    elif opcion == "2":
        print("\n--- TODOS LOS EMPLEADOS ---")
        if len(nombres) == 0:
            print("No hay empleados registrados")
        else:
            print("Nombre               Cargo           Salario")
            print("-" * 45)
            for i in range(len(nombres)):
                salario = valores_hora[i] * horas[i]
                print(f"{nombres[i]:<20} {cargos[i]:<15} ${salario:,.0f}")
    
    # Opción 3: Ver total de nómina
    elif opcion == "3":
        print("\n--- TOTAL NÓMINA ---")
        total = 0
        for i in range(len(nombres)):
            salario = valores_hora[i] * horas[i]
            total = total + salario
        print(f"Total de la nómina: ${total:,.0f}")
    
    # Opción 4: Eliminar empleado
    elif opcion == "4":
        print("\n--- ELIMINAR EMPLEADO ---")
        try:
            id_eliminar = int(input("Ingrese el ID del empleado a eliminar: "))
            # Buscar el ID en la lista
            encontrado = False
            for i in range(len(ids)):
                if ids[i] == id_eliminar:
                    print(f"Empleado a eliminar: {nombres[i]}")
                    confirmar = input("¿Confirma eliminación? (s/n): ")
                    if confirmar.lower() == "s":
                        # Eliminar de todas las listas en la misma posición
                        ids.pop(i)
                        nombres.pop(i)
                        correos.pop(i)
                        telefonos.pop(i)
                        valores_hora.pop(i)
                        horas.pop(i)
                        cargos.pop(i)
                        print("Empleado eliminado")
                    else:
                        print("Eliminación cancelada")
                    encontrado = True
                    break
            
            if not encontrado:
                print("Empleado no encontrado")
        except:
            print("Error: Ingrese un ID válido")
    
    # Opción 5: Salir
    elif opcion == "5":
        print("¡Hasta luego!")
        break
    
    # Opción inválida
    else:
        print("Opción inválida")