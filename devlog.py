from cli import parser_cli
from storage import (
    add_entry,
    show_entries,
    search_entry,
    delete_line,
    load_entry,
    total_entries,
    calculate_streak,
    entries_per_tag,
    export_to_markdown,
)

args = parser_cli()
entries = load_entry()

USAGE = (
    "usage:\n"
    "  python3 devlog.py --add 'text' --tag 'tag'\n"
    "  python3 devlog.py --list\n"
    "  python3 devlog.py --search 'word'\n"
    "  python3 devlog.py --count 'total number of elements'\n"
    "  python3 devlog.py --delete 'word'  (Note: deletes every entry whose text or tag is exactly this word)\n"
    "  python3 devlog.py --stats"
    "  python3 devlog.py --export 'export to markdown file'"
)

def main() -> None:

    match vars(args):

        case {"list":True}:
             show_entries(entries)

        case {"add":str(text), "tag":tag}:
            add_entry(text,tag)

        case {"search":str(word), "tag":tag}:
            search_list = search_entry(word)
            for item in search_list:
                print(item)

        case {"delete":str(word), "tag":tag}:
            delete_line(word)

        case {"stats":True}:
            calculate_streak(entries)
            total_entries(entries)
            entries_per_tag(entries)     
        
        case {"export":True}:
            export_to_markdown(entries)

        case _:
            print(USAGE)


if __name__ == "__main__":
    main()
