from monitor import monitor1
from log_generator import gen
from logapp import app
import threading
def get_monitor():
    monitor1()
def get_gen():
    gen()
if __name__=="__main__":

    t1=threading.Thread(target=get_monitor,daemon=True)
    t2=threading.Thread(target=get_gen,daemon=True)
    t1.start()
    t2.start()
    print("System started...")
    app.run(debug=True)