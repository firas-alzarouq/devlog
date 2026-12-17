import datetime

x = input("enter your entry: ")
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

with open("save.txt","a") as f:
    f.write(f"{now} | {x}\n")

with open("save.txt") as f:
    print(f.read())