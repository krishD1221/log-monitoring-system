import time
from log_dbase import insert_log
from logger_sys import logger
from threading import Thread
from log_generator import gen

def monitor1():
    logger.info(f"Stored.log:{"monitor started"}")
    try:
        f=open("app.log","r")
        f.seek(0,2)
    except Exception as e:
        logger.error(f"Failed to open log file:{e}")
    while True:
        line=f.readline()
        if not line:
            time.sleep(2)
            continue
        if "ERROR" in line or "WARNING" in line:
            parts=line.strip().split(" - ",1)
            if len(parts)<2:
                continue
            timestamp=parts[0]
            message=parts[1]
            if "ERROR" in message:
                level="ERROR"
            else:
                level="WARNING"
            logger.info(f"{level} message logged")
            try:
                insert_log(timestamp,level,message)
            except Exception as e:
                logger.error(str(e))
                 
            


"""t1=Thread(target=monitor1())
t2=Thread(target=gen())
t1.start()
t2.start()"""
