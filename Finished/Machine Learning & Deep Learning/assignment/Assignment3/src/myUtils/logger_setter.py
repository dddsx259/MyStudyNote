import logging
import os

def set_logger(log_dir, 
               log_name,
               log_level=logging.INFO):
    log_path = f"{log_dir}/{log_name}.log"
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_path),
            logging.StreamHandler()
        ],
        force=True
    )
    logging.debug(f"Logger initialized. Log file: {log_path}")