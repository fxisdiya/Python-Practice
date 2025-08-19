# Logging
# Create a log file such as when the content of log file exceeds the 1000 line, the new log file should get created and the older log file should be renamed to {logfilename}0.log , {logfilename}1.log , {logfilename}2.log etc.

import logging
import os
import shutil

LOG_FILE = "output.log"
MAX_LINES = 1000

def rotate_logs():
    """Rotate log files: output.log → output0.log, output0.log → output1.log, etc."""
    # Find highest existing index
    i = 0
    while os.path.exists(f"output{i}.log"):
        i += 1

    # Rename in reverse order to avoid overwriting
    for j in range(i, 0, -1):
        shutil.move(f"output{j-1}.log", f"output{j}.log")

    # Rename current log
    if os.path.exists(LOG_FILE):
        shutil.move(LOG_FILE, "output0.log")


def get_line_count(file_path):
    """Return the number of lines in a file."""
    if not os.path.exists(file_path):
        return 0
    with open(file_path, "r") as f:
        return sum(1 for _ in f)


# Configure logger
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Example: writing logs and rotating when needed
for i in range(5000):
    logging.info(f"Hello World {i+1}")

    if (i + 1) % 50 == 0:  # Check every 50 logs for efficiency
        if get_line_count(LOG_FILE) >= MAX_LINES:
            logging.shutdown()
            rotate_logs()
            logging.basicConfig(
                filename=LOG_FILE,
                level=logging.INFO,
                format="%(asctime)s - %(levelname)s - %(message)s"
            )

logging.shutdown()
