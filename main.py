import time
from datetime import datetime

asistentes_unicos = set()
registro_horas = {}


def registrar_asistencia(nombre):
    """
    Registra la asistencia de una persona.
    """
    nombre = nombre.strip().title() 
    
    if not nombre:
        print("🛑 El nombre no puede estar vacío.")
        return False
        
    # 1. Verificar si ya asistió
    if nombre in asistentes_unicos:
        print(f"❌ **Error:** '{nombre}' ya fue registrado a las {registro_horas[nombre]}.")
        return False
    
    # 2. Registrar la asistencia
    else:
        hora_actual = datetime.now().strftime("%H:%M:%S")
        
        asistentes_unicos.add(nombre)
        registro_horas[nombre] = hora_actual
        
        print(f"✅ Asistencia registrada para **{nombre}** a las {hora_actual}.")
        return True

def verificar_asistencia(nombre):
    """
    Verifica si una persona específica ya ha asistido.
    """
    nombre = nombre.strip().title()
    
    if nombre in asistentes_unicos:
        hora_ingreso = registro_horas[nombre]
        print(f"🔎 **'{nombre}'** **SÍ** está registrado. Ingreso: {hora_ingreso}.")
        return True
    else:
        print(f"🔎 **'{nombre}'** **NO** se encuentra registrado.")
        return False

def mostrar_total_asistentes():
    """
    Muestra el número total de asistentes únicos.
    """
    total = len(asistentes_unicos)
    print("\n--- 📊 Resumen de Asistencia ---")
    print(f"Total de asistentes únicos registrados: **{total}** personas.")
    
    if total > 0:
        print("\nLista de asistentes y hora de registro:")
        for nombre, hora in registro_horas.items():
            print(f"* {nombre} (Registrado a las {hora})")
    
    return total


def modo_registro_admin():
    """
    Permite al administrador ingresar nombres interactivamente.
    """
    print("\n\n" + "="*50)
    print("      🔑 **MODO REGISTRO DE ASISTENCIA (ADMIN)** 🔑")
    print("==================================================")
    
    while True:
       
        nombre_ingresado = input("▶️ Ingrese Nombre del Asistente (o escriba 'SALIR' para terminar): ").strip()
        
        if nombre_ingresado.upper() == "SALIR":
            print("\n👋 Saliendo del modo de registro. Volviendo al menú principal.")
            break
        
        registrar_asistencia(nombre_ingresado)
        print("-" * 50)
        

def menu_principal():
    """
    Menú principal que dirige las acciones del administrador.
    """
    while True:
        print("\n" + "="*50)
        print("      🎓 **SISTEMA DE CONTROL DE ASISTENCIA** 🎓")
        print("="*50)
        print("1. Iniciar Registro de Asistencia (Admin)")
        print("2. Verificar Asistencia de una Persona")
        print("3. Mostrar Total y Lista de Asistentes")
        print("4. Salir del Programa")
        print("="*50)
        
        opcion = input("Elige una opción (1-4): ")
        
        if opcion == '1':
            modo_registro_admin()
        elif opcion == '2':
            nombre_a_verificar = input("➡️ Ingrese el nombre a verificar: ")
            verificar_asistencia(nombre_a_verificar)
        elif opcion == '3':
            mostrar_total_asistentes()
        elif opcion == '4':
            print("\n🚨 El sistema de control de asistencia ha finalizado. ¡Hasta pronto! 🚨")
            break
        else:
            print("\n🚫 Opción no válida. Por favor, intente de nuevo.")

# Ejecutar la aplicación
if __name__ == "__main__":
    menu_principal()