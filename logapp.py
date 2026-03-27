from flask import Flask,request,jsonify
from log_dbase import get_logs,get_limit
from logger_sys import logger
app=Flask(__name__)
try:
    @app.route("/log")
    def log_det():
        result=get_logs()
        return jsonify(result) 
except Exception as e: 
    logger.error(f"API error:{e}")
    print(jsonify({"error":"Something went wrong"}))

@app.route("/get")
def choice():
    level=request.args.get("level")
    
    if level:
        return jsonify(get_limit(level))
    else:
        return jsonify(get_logs())
    
if __name__=="__main__":
    app.run(debug=True)

