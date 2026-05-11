from datetime import datetime
import time

with open("study.csv", "a") as file:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    user = input("How long are you gonna study? ")
    output = f"[{timestamp}] I studied for {user}"
    file.write(output + "\n")
    
    topic = input("What topic are you gonna study? ")
    topic1 = f"[{timestamp}] The topic is {topic}"
    file.write(topic1 + "\n")

with open("study.csv", "r") as file:
    records = file.read()
    print(records)
    