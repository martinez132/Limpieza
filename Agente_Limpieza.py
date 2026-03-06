import random

def main():
    # Definimos las habitaciones
    habitaciones = ["Sala", "Cocina", "Dormitorio"]
    
    # Estados aleatorios iniciales
    estados = {hab: random.choice(['Limpio', 'Sucio']) for hab in habitaciones}
    
    # Posición inicial aleatoria
    habitacion_actual = random.choice(habitaciones)
    
    # Conjunto de habitaciones visitadas
    visitadas = set()
    
    print("=== Inicio de la simulacion ===")
    print(f"Estado inicial: {estados}")
    print(f"El robot comienza en: {habitacion_actual}\n")
    
    while len(visitadas) < len(habitaciones):
        # Mostrar estado de todas las habitaciones
        print("Estado actual de las habitaciones:")
        for hab in habitaciones:
            print(f"  {hab}: {estados[hab]}")
    
        print(f"\nEl agente esta en: {habitacion_actual}")
        
        # Acción según estado
        if estados[habitacion_actual] == 'Sucio':
            print(f"Limpiando {habitacion_actual}...")
            estados[habitacion_actual] = 'Limpio'
        else:
            print(f"{habitacion_actual} ya esta limpia. Moviendose a la siguiente habitacion...")
        
        # Marcar como visitada
        visitadas.add(habitacion_actual)
        
        # Verificar si ya terminamos
        if len(visitadas) == len(habitaciones):
            break
        
        # Moverse a la siguiente habitación 
        idx_actual = habitaciones.index(habitacion_actual)
        idx_siguiente = (idx_actual + 1) % len(habitaciones)
        habitacion_actual = habitaciones[idx_siguiente]
        
        print()
    
    print("¡Todas las habitaciones han sido revisadas y limpiadas!")
    print("Estado final:", estados)

if __name__ == "__main__":
    main()