import logging
import os
import sys

def setup_logger(log_file=None):
    logger = logging.getLogger("task_manager")
    logger.setLevel(logging.INFO)

    if logger.handlers:
        return logger

    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    log_file = log_file or os.getenv("TASK_MANAGER_LOG_FILE", "task_manager.log")
    log_directory = os.getenv("TASK_MANAGER_LOG_DIR", "logs")

    try:
        os.makedirs(log_directory, exist_ok=True)
        file_handler = logging.FileHandler(
            os.path.join(log_directory, log_file), encoding="utf-8"
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    except OSError:
        stream_handler = logging.StreamHandler(sys.stdout)
        stream_handler.setFormatter(formatter)
        logger.addHandler(stream_handler)

    return logger