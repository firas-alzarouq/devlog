import datetime
import json
import argparse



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


parser = argparse.ArgumentParser()
parser.add_argument("--list", action="store_true", help="show all entries")
parser.add_argument("--add", action="store_true", help="add entries")
args = parser.parse_args()


if args.list:

    show_entries()
    
elif args.add:

    add_entry()

else: print("usage: python3 devlog.py --add or --list")





