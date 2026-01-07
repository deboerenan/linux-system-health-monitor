import os
import time
import logging

from checks.cpu import check_cpu
from checks.memory import check_memory
from checks.disk import check_disk

# garantir pasta de logs
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/system.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

INTERVAL = 10  # segundos

logging.info("Monitor de sistema iniciado")

try:
    while True:
        logging.info("Início da verificação do sistema")

        check_cpu()
        check_memory()
        check_disk()

        logging.info("Fim da verificação")
        time.sleep(INTERVAL)

except KeyboardInterrupt:
    logging.info("Monitor interrompido pelo usuário")

