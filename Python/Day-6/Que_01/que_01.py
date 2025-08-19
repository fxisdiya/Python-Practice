# Create a log file using logger module. Write a function display_words() in python to read lines from a text file "story.txt" (take the file name from user), and display those words in INFO level log, for those words which are less than 4 characters needs to be logged as in CRITICAL level log.  If user enter the wrong file name in input then raise ERROR in log file
import logging

logging.basicConfig(
    filename="output.log",       # Log file name
    level=logging.INFO,          # Minimum log level to capture
    format="%(asctime)s - %(levelname)s - %(message)s"  # Log format
)


def display_words(file_name):
    try:
        with open(file_name, 'r') as f:
            for line in f:
                for word in line.split():
                    if len(word) < 4:
                        logging.critical(word)
                    else:
                        logging.info(word)
    except FileNotFoundError:
        logging.error("File not found")


file_input = input("Enter the file name: ")
display_words(file_input)
