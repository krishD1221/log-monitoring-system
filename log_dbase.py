from  config import DB_F
def insert_log(timestamp,level,message):
    import sqlite3
    try:
        conn=sqlite3.connect(DB_F)
    except:
        print("Data base not found")
        exit(1)

    cursor=conn.cursor()
    cursor.execute("""INSERT INTO log(time,level,message) VALUES(?,?,?)""",(timestamp,level,message))
    conn.commit()
    conn.close()

def get_logs():
    import sqlite3
    try:
        conn=sqlite3.connect(DB_F)
    except:
        print("Data base not found")
        exit(1)
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM log ORDER BY id DESC")
    rows=cursor.fetchall()
    conn.close()
    result=[]
    for row in rows:
        result.append({"id":row[0],"time":row[1],"level":row[2],"message":row[3]})
    
    return result


def get_limit(level1):
    import sqlite3
    try:
        conn=sqlite3.connect(DB_F)
    except:
        print("Data base not found")
        exit(1)
    cursor=conn.cursor()
    cursor.execute("""SELECT*FROM log WHERE level=? ORDER BY id DESC LIMIT 2""",(level1,))
    rows=cursor.fetchall()
    
    conn.close() 
    for row in rows:
        
        return{"id":row[0],"time":row[1],"level":row[2],"message":row[3] }
    


