import psutil
import logging


def check_disk(threshold=80, path="/"):
    disk = psutil.disk_usage(path)
    usage = disk.percent

    if usage >= threshold:
        logging.warning(f"Disco cheio ({path}): {usage}%")
    else:
        logging.info(f"Disco OK ({path}): {usage}%")

    return usage
