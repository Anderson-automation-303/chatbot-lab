import psutil
import platform
from datetime import datetime
from colorama import Fore, init

init()


def log_event(event):
    with open("bot.log" , "a") as f:
        f.writer(f"{datetime.now()} - {event}\n")

def get_cpu():
    return f"CPU Usage: {psutil.cpu_percent()}%"

def get_memory():
    memory = psutil.virtual_memory()
    return f"Memory Usage: {memory.percent}%"

def get_disk():
    disk = psutil.disk_usage('/')
    free_gb = disk.free / (1024 ** 3)
    return f"Free Disk Space: {free_gb:.2f} GB"

def get_system():
    return f"System: {platform.system()} {platform.release()}"

def get_time():
    return f"Current Time: {datetime.now()}"


print("=== IT Assistant Bot ===")
print("Type 'help' for commands.")
print("Type 'exit' to quit.\n")


commands = {
    "cpu": get_cpu,
    "memory": get_memory,
    "disk": get_disk,
    "system": get_system,
    "time": get_time,
}

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Bot: Goodbye!")
        break

    elif  user_input == "help":
         print("""
 Commands:
 - cpu
 - memory
 - disk
 - system
 - time
 - exit
""")

    elif user_input in commands:
        result = commands[user_input]()
        print("Bot:" , result)


    else:
        print("Bot: Unknown command.")       

 
