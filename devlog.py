import datetime
import json
import argparse


entries = []

def main():

# parser for CLI use
    parser = argparse.ArgumentParser()
    parser.add_argument("--list", action="store_true", help = "show all entries")
    parser.add_argument("--search", type=str, help = "search for any value in the json file")
    parser.add_argument("--delete", type=str, help = "delete any line by passing a specific word")
    parser.add_argument("--add", type=str, help = "add a new text entry")
    parser.add_argument("--tag", type=str, help = "add a tag ")
    args = parser.parse_args()

# open the file and load all valid entries into the list
    try:
        with open("save.txt") as f:

            for line in f:

                try:
                    entry = json.loads(line)
                    entries.append(entry)
                except json.decoder.JSONDecodeError:
             
                 continue

    except FileNotFoundError:
        pass
    
# add a new JSON entry to the file
    def add_entry():
        entry = args.add
        tag = args.tag
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        entry_data = {"time":now,"text":entry,"tag":tag}
    
        with open("save.txt","a") as f:
            f.write(f"{json.dumps(entry_data, ensure_ascii = False)}\n")
    
    

# list all entries in the file
    def show_entries():
                for entry in entries:
                     print(f"{entry["time"]} | {entry["text"]} | {entry["tag"]}")

# search for a value in the JSON file (matches text or tag)
    def search_entry():

        key_value = args.search
        for entry_ in entries:

            if entry_['text'] == key_value or entry_['tag'] == key_value:
                print(entry_)


# delete every line whose text or tag matches the word passed after --delete
    def delete_line():
        keept = []
        try:
         with open("save.txt") as f:
                
                for line in f:
                    
                    try:
                      entry = json.loads(line)
                      
                    except json.decoder.JSONDecodeError:
                     keept.append(line)
                     continue
                    
                    if entry['text'] == args.delete or entry['tag'] == args.delete:
                         continue
                    
                    keept.append(line)
        except FileNotFoundError:
         return

        with open("save.txt", "w") as f:
            f.writelines(keept)

    
# if --list was passed
    if args.list:
    
        show_entries()
# elif --add was passed
    elif args.add:
    
        add_entry()
# elif --search was passed
    elif args.search:

        search_entry()

    elif args.delete:

        delete_line()

# if devlog.py is run without any argument, show the usage help on the screen
    else: print("usage: 1) 'python3 devlog.py --add 'your_text' --tag 'your_tag' ' \n 2) 'python3 --list' |3) python3 devlog.py --search 'key_value'| 4)python3 devlog.py --delete 'key_value #Note this delete the key_value and its line' ")



if __name__ == "__main__":
    main()