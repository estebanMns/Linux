import psutil
import time
import os

def monitor_cpu():
    try:
        while True:
            os.system('clear')
            print(f"{'PID':<10} | {'Nombre':<25} | {'CPU %':<10}")
            print("-" * 50)

            # Obtener procesos ordenados por uso de CPU
            procesos = sorted(psutil.process_iter(['pid', 'name', 'cpu_percent']), 
                              key=lambda x: x.info['cpu_percent'], 
                              reverse=True)[:10]

            for p in procesos:
                print(f"{p.info['pid']:<10} | {p.info['name']:<25} | {p.info['cpu_percent']}%")

            print("\nDistribución por Núcleos (Core Load):")
            # Muestra el uso individual de cada núcleo
            cores = psutil.cpu_percent(percpu=True)
            for i, percentage in enumerate(cores):
                barras = "█" * int(percentage / 5)
                print(f"Núcleo {i}: [{barras:<20}] {percentage}%")

            time.sleep(1)
    except KeyboardInterrupt:
        print("\nMonitoreo finalizado.")

if __name__ == "__main__":
    monitor_cpu()
