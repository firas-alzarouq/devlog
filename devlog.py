import datetime
import json
import argparse


def main():
    
    parser = argparse.ArgumentParser()
    parser.add_argument("--list", action="store_true", help="show all entries")
    
    parser.add_argument("--add", type=str, help="add a new entry")
    parser.add_argument("--tag", type=str, help="tag for the new entry")
    args = parser.parse_args()
    
    
    def add_entry():
        entry = args.add
        tag = args.tag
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
    
    
    if args.list:
    
        show_entries()
        
    elif args.add:
    
        add_entry()
    
    else: print("usage: 1) 'python3 devlog.py --add 'your_text' --tag 'your_tag' ' | 2) 'python3 --list'")
    
if __name__ == "__main__":
    main()


