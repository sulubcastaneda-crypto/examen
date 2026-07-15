import os
import sys
import random
import time

# Caracteres Matrix
CHARS = "ﾊﾐﾋｰｳﾆｭﾘﾗﾒﾓﾔﾕﾗﾘ-ﾌﾀﾞﾅﾆﾇﾊﾐﾊﾐﾋｰｳﾆｭﾘﾗﾒﾓﾔﾕﾗﾘﾌﾀﾞﾅﾆﾇ"
GREEN = "\033[32m"
BRIGHT_GREEN = "\033[92m"
RESET = "\033[0m"
CLEAR = "\033[2J"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"

def get_terminal_size():
    """Obtiene el tamaño de la terminal"""
    return os.get_terminal_size().columns, os.get_terminal_size().lines

def matrix_rain(duration=None):
    """
    Crea el efecto de lluvia Matrix
    
    Args:
        duration: Duración en segundos (None = infinito)
    """
    width, height = get_terminal_size()
    
    # Inicializar columnas
    columns = [random.randint(0, height) for _ in range(width)]
    
    # Ocultar cursor
    sys.stdout.write(HIDE_CURSOR)
    sys.stdout.flush()
    
    start_time = time.time()
    
    try:
        while True:
            # Verificar duración
            if duration and (time.time() - start_time) > duration:
                break
            
            # Limpiar pantalla
            sys.stdout.write(CLEAR)
            sys.stdout.write(f"\033[H")  # Mover cursor a inicio
            
            # Dibujar columnas
            for col in range(width):
                # Generar posición aleatoria
                if random.random() < 0.5:
                    columns[col] = random.randint(0, height)
                
                # Posición actual
                pos = columns[col] % height
                
                # Dibujar carácter
                char = random.choice(CHARS)
                
                # Efecto de brillo (carácter más brillante al final)
                color = BRIGHT_GREEN if random.random() < 0.3 else GREEN
                
                sys.stdout.write(f"\033[{pos};{col}H{color}{char}{RESET}")
            
            sys.stdout.flush()
            
            # Velocidad de la lluvia
            time.sleep(0.05)
    
    except KeyboardInterrupt:
        pass
    finally:
        # Mostrar cursor y limpiar
        sys.stdout.write(SHOW_CURSOR)
        sys.stdout.write(CLEAR)
        sys.stdout.write(f"\033[H")
        sys.stdout.flush()

if __name__ == "__main__":
    print("🟢 Matrix Rain - Presiona Ctrl+C para salir")
    time.sleep(2)
    matrix_rain()