# Implement simple function which takes name as input and returns "hello <name>" after 1 second.
# Do it for N names using multithreading and multiprocessing.

import time
from threading import Thread
from multiprocessing import Process
def demo(name):
    time.sleep(5)
    print("Hello" + " "+name)
demo("Diya")