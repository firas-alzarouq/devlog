import argparse


def parser_cli() -> argparse.Namespace:  # parser for CLI use
    parser = argparse.ArgumentParser()
    parser.add_argument("--list", action="store_true", help="show all entries")
    parser.add_argument(
        "--search", type=str.lower, help="search for any value in the json file"
    )
    parser.add_argument(
        "--delete", type=str.lower, help="delete any line by passing a specific word"
    )
    parser.add_argument(
        "--stats",
        action="store_true",
        help="show current streak |total number of elements |entries per tag",
    )
    parser.add_argument(
        "--export",
        action="store_true",
        help="export json file to markdown **values only",
    )
    parser.add_argument("--add", type=str.lower, help="add a new text entry")

    parser.add_argument("--tag", type=str.lower, help="add a tag ")
    return parser.parse_args()