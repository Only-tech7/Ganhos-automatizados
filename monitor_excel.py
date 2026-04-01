import time
import subprocess
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

arquivo = "GANHOS AGENDOR.xlsx"

class MonitorHandler(FileSystemEventHandler):

    def on_modified(self, event):
        if arquivo in event.src_path:
            print("📊 Planilha alterada! Aguardando salvamento...")

            # espera o Excel terminar de salvar / sincronizar
            time.sleep(8)

            print("🚀 Atualizando SQL...")
            subprocess.run(["python", "importar_ganhos_sql.py"])


if __name__ == "__main__":
    path = "."
    event_handler = MonitorHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=False)
    observer.start()

    print("👀 Monitorando alterações no Excel...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()