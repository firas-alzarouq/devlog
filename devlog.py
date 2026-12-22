from cli import parser_cli
from storage import add_entry,show_entries,search_entry,delete_line,load_entry,total_entries,calculate_streak,entries_per_tag

args = parser_cli()

USAGE = (
   
    "usage:\n"
    "  python3 devlog.py --add 'text' --tag 'tag'\n"
    "  python3 devlog.py --list\n"
    "  python3 devlog.py --search 'word'\n"
    "  python3 devlog.py --count 'total number of elements'\n"
    "  python3 devlog.py --delete 'word'   (Notee any line contain this word will be deleted"
)




def main():

    load_entry()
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

    elif args.stats:
        
        calculate_streak()
        total_entries()
        entries_per_tag()
    
    # if devlog.py is run without any argument, show the usage help on the screen
    else:
        print(USAGE)
        



if __name__ == "__main__":
 main() 


