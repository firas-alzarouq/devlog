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
def add_entry(entry = args.add,tag = args.tag):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    entry_data = {"time":now,"text":entry,"tag":tag}

    with open("save.json","a") as f:
        f.write(f"{json.dumps(entry_data, ensure_ascii = False)}\n")

    return entry_data
 
 
 # list all entries in the file
def show_entries():
    for entry in entries:
        print(f"{entry["time"]} | {entry["text"]} | {entry["tag"]}")
    return entries


 # search for a value in the JSON file (matches text or tag)
def search_entry(key_value = args.search):
     return_list = []
     for entry_ in entries:
         if entry_['text'] == key_value or entry_['tag'] == key_value:
            return_list.append(entry_)
            print(entry_)
     return return_list
             
             
 # delete every line whose text or tag matches the word passed after --delete
def delete_line(k=args.delete):
     keept = []
     deleted = []
     try:
      with open("save.json") as f:
             
             for line in f:
                 
                 try:
                   entry = json.loads(line)
                   
                 except json.decoder.JSONDecodeError:
                  keept.append(line)
                  continue
                 
                 if entry['text'] == k or entry['tag'] == k:
                      deleted.append(line)
                      continue
                 
                 keept.append(line)
     except FileNotFoundError:
      return
     with open("save.json", "w") as f:
         f.writelines(keept)
     return deleted

def total_entries():
    print("total number of elements =" ,len(entries))


time_list = []
def calculate_streak():

    streak = 0
    for i in entries:
        time_list.append(datetime.date.fromisoformat(i['time'][:10]))
    streak = 1 if time_list else 0 
    for t,b in zip(time_list[::-1],time_list[::-1][1:]):
       if (t - b).days == 1:
           streak = streak + 1
       elif t == b :
           continue
       else:
           break
    print("current streak is ", streak)


def entries_per_tag():
    counts = {}
    for i in entries:
        tag = i["tag"]
        counts[tag] = counts.get(tag, 0) + 1
    
    result = {tag: f"{count} times" for tag, count in counts.items()}
    print(result)


  




