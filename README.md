#Log Monitoring System
A real-time log monitoring system built using python,SQLite,Flask,and threading

##Features
-Generates logs continuously(simulated system logs)
-Monitors log file in real-time using file pointer
-Fileters critical logs (ERROR,WARNING)
-Stores logs in SQLITE database
-Provides REST API using Flask
-Supports query parameters(level)
-Implements application logging using Python logging module
-Uses threading to run generator and monitor concurrently

#System Flow
Log Generator->app.log Generates continuous log entries 
Monitor->reads new logs
Filter->ERROR/WARNING
SQLite->store logs
Flask API->exposes logs

##How to Run
bash 
python main.py

Then open 
http://127.0.0.1:5000/logs

API Examples
/get
/log
/get?level=ERROR

