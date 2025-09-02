from invoke import task
import subprocess

@task
def start(c):
    global process
    process = subprocess.Popen(["uvicorn", "main:app", "--reload"])
    print("Server started. PID:", process.pid)


