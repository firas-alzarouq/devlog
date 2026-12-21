import json
import datetime
from cli import parser_cli

args = parser_cli()

entries = []
 
def load_entry():
        # open the file and load all valid entries into the list
    try:
         with open("save.json") as f:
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

    with open("save.json","a") as f:
        f.write(f"{json.dumps(entry_data, ensure_ascii = False)}\n")
 
 
 # list all entries in the file
def show_entries():
    for entry in entries:
        print(f"{entry["time"]} | {entry["text"]} | {entry["tag"]}")
    return entries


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
      with open("save.json") as f:
             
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
     with open("save.json", "w") as f:
         f.writelines(keept)