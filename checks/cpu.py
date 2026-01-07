import psutil
import logging


def check_cpu(threshold=80):
    cpu = psutil.cpu_percent(interval=1)

    if cpu >= threshold:
        logging.warning(f"CPU alta: {cpu}%")
    else:
        logging.info(f"CPU OK: {cpu}%")

    return cpu

