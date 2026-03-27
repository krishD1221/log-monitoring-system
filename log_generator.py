import time
import random
from config import SLEEP_T
def gen():
    levels=["INFO","WARNING","ERROR"] 
    while True: 
        level=random.choice(levels)
        message=f"{level} Something happend"
        now=time.strftime("%Y-%M-%D %H-%M-%S")
        log=f"{now} - {message}"

        with open("app.log","a") as f:
            f.write(log+"\n")
        
        time.sleep(SLEEP_T)

