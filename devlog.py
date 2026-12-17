import datetime

def add_entry():
    entry = input("enter your entry: ")
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    with open("save.txt","a") as f:
        f.write(f"{now} | {entry}\n")

def show_entries():
    with open("save.txt") as f:
        print(f.read())


add_entry()
show_entries()