import psutil
import logging


def check_memory(threshold=75):
    memory = psutil.virtual_memory()
    usage = memory.percent

    if usage >= threshold:
        logging.warning(f"Memória alta: {usage}%")
    else:
        logging.info(f"Memória OK: {usage}%")

    return usage
