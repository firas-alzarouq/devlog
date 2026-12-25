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
)


def main() -> None:

    # if --list was passed
    if args.list:
        show_entries(entries)

    # elif --add was passed
    elif args.add:
        add_entry()

    # elif --search was passed
    elif args.search:
        search_list = search_entry()
        for i in search_list:
            print(i)

    elif args.delete:
        delete_line()

    elif args.stats:
        calculate_streak(entries)
        total_entries(entries)
        entries_per_tag(entries)

    elif args.export:
        export_to_markdown(entries)

    # if devlog.py is run without any argument, show the usage help on the screen
    else:
        print(USAGE)


if __name__ == "__main__":
    main()