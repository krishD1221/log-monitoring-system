import sqlite3
import config
conn=sqlite3.connect(config.DB_F)
cursor=conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS log(id INTEGER PRIMARY KEY,time TEXT,level TEXT,message TEXT)""")
conn.commit()
conn.close()

