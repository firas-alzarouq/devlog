import json
import datetime
import os
entries: list[dict] = []

SAVE_FILE = "save.json"
# open the file and load all valid entries into the list
def load_entry() -> list[dict]:
    entries.clear()
    try:
        with open(SAVE_FILE,encoding="utf-8") as f:
            for line in f:
                try:
                    entry = json.loads(line)
                    entries.append(entry)
                except json.decoder.JSONDecodeError:

                    continue
    except FileNotFoundError:
        pass
    return entries


# add a new JSON entry to the file
def add_entry(entry : str | None, tag : str | None) -> dict:
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    entry_data = {"time": now, "text": entry, "tag": tag}

    with open(SAVE_FILE, "a",encoding="utf-8") as f:
        f.write(f"{json.dumps(entry_data, ensure_ascii = False)}\n")
    return entry_data


# list all entries in the file
def show_entries(entries) -> list[dict]:
    for entry in entries:
        print(f"{entry["time"]} | {entry["text"]} | {entry["tag"]}")
    return entries

# search for a value in the JSON file (matches text or tag)
def search_entry(key_value : str |None) -> list[dict]:
    return_list = []
    for entry_ in entries:
        if entry_["text"] == key_value or entry_["tag"] == key_value:
            return_list.append(entry_)
    return return_list


# delete every line whose text or tag matches the word passed after --delete
def delete_line(word : str | None ) -> list[dict] | None:
    keept = []
    deleted = []
    try:
        with open(SAVE_FILE, encoding="utf-8") as f:

            for line in f:

                try:
                    entry_d = json.loads(line)

                except json.decoder.JSONDecodeError:
                    keept.append(line)
                    continue

                if entry_d["text"] == word or entry_d["tag"] == word:
                    deleted.append(entry_d)
                    continue

                keept.append(line)
    except FileNotFoundError:
        return
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        f.writelines(keept)
    return deleted



def total_entries(entries) -> None:
    print("total number of elements =", len(entries))


def calculate_streak(entries) -> None:
    time_list = []
    streak = 0
    for i in entries:
        time_list.append(datetime.date.fromisoformat(i["time"][:10]))
    time_list.sort()

    if time_list and (datetime.date.today() - time_list[-1]).days <= 1:
        streak = 1
        for t, b in zip(time_list[::-1], time_list[::-1][1:]):
            if (t - b).days == 1:
                streak = streak + 1
            elif t == b:
                continue
            else:
                break
    print("current streak is ", streak)


def entries_per_tag(entries) -> None:
    counts = {}
    for i in entries:
        tag = i["tag"]
        counts[tag] = counts.get(tag, 0) + 1

    result = {tag: f"{count} times" for tag, count in counts.items()}
    print(result)

def export_to_markdown (entries) -> None:
    with open("markdown-from-json.md","w",encoding="utf-8") as f:
        f.write("## exported Values \n\n")
        for a in entries:
            f.write(f"```{a["time"]} | {a["text"]} | {a["tag"]}```\n")


