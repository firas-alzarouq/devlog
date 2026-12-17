import datetime
import json

def add_entry():
    entry = input("enter your entry: ")
    tag = input("enter tag (e.g. bug): " )
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    entry_data = {"time":now, "text":entry, "tag":tag}
    
    
    with open("save.txt","a") as f:
        f.write(f"{json.dumps(entry_data, ensure_ascii = False)}\n")

def show_entries():
    with open("save.txt") as f:
        for line in f:
            try:
                entry = json.loads(line)

            except json.decoder.JSONDecodeError:
                continue
            print(f"{entry["time"]} [{entry["text"]}] {entry["tag"]}")

add_entry()
show_entries()