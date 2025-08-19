# Create a json file in following format.	{
# ""folder_name_1"": [filename_1, filename_2, ....],
# ""folder_name_2"": [filename_1, filename_2, ....
#     	.
#     	.
#     	.
# 	}
# Fetch folder names from the json file and if that folder is present in a predefined location using pythonic way then check if all the files mentioned in the list is present or not.
#    Print all the files as INFO level log which are present in the folder.
#    Print all the files as CRITICAL level log which are not present in the folders in log files.

import os
import json
import logging


logging.basicConfig(
    filename="file_check.log",    # All logs will be stored here
    level=logging.INFO,           # Capture INFO and above
    format="%(asctime)s - %(levelname)s - %(message)s"
)


BASE_PATH = r"C:\Users\tdiya\Downloads\7th-sem DS"


with open("demo.json", "r") as f:
    folders_data = json.load(f)


for folder_name, files in folders_data.items():
    folder_path = os.path.join(BASE_PATH, folder_name)

    if os.path.isdir(folder_path):  # Folder exists
        for file_name in files:
            file_path = os.path.join(folder_path, file_name)

            if os.path.isfile(file_path):
                logging.info(f"File present: {file_path}")
            else:
                logging.critical(f"File missing: {file_path}")
    else:
        logging.critical(f"Folder missing: {folder_path}")
