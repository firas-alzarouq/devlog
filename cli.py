import argparse


def parser_cli():
    # parser for CLI use
    parser = argparse.ArgumentParser()
    parser.add_argument("--list", action="store_true", help = "show all entries")
    parser.add_argument("--search", type=str, help = "search for any value in the json file")
    parser.add_argument("--delete", type=str, help = "delete any line by passing a specific word")
    parser.add_argument("--count", action="store_true", help = "total number of elements")
    parser.add_argument("--stats", action="store_true", help = "total number of elements")
    parser.add_argument("--add", type=str, help = "add a new text entry")

    parser.add_argument("--tag", type=str, help = "add a tag ")
    return parser.parse_args()

