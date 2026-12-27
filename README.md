# devlog

A simple Python command-line tool for logging the bugs you fix and what you learn from them.

Built in public as a 14-day challenge: one small feature per day.

## Features

- Save timestamped entries to a JSON file
- List all entries
- Add tags to entries
- Search and delete entries
- Stats: total entries, streak, entries per tag
- Export to Markdown
- Tests and CI

## Requirements

- Python 3.10+

## Install

```bash
git clone https://github.com/firas-alzarouq/devlog.git
cd devlog
```

## Usage

| Command | What it does |
|---|---|
| `--add "text"` | Add a new entry |
| `--tag name` | Tag the entry (use with `--add`) |
| `--list` | Show all entries |
| `--search word` | Search entries |
| `--delete word` | Delete by a matching word |
| `--stats` | Show streak, total and entries per tag |
| `--export` | Export entry values to Markdown |
| `--help` | Show help |

Examples:

```bash
python devlog.py --add "fixed IndexError in search" --tag bug
python devlog.py --list
python devlog.py --search indexerror
python devlog.py --delete indexerror
python devlog.py --stats
python devlog.py --export
```

Entries are saved to `save.json` with the date and time.

## Tests

```bash
pip install pytest
pytest
```

## Roadmap

### Week 1: Core

- [x] Day 1: `input()` and print
- [x] Day 2: save entries to a file with the date
- [x] Day 3: functions (`add_entry`, `show_entries`)
- [x] Day 4: JSON storage
- [x] Day 5: `argparse` commands
- [x] Day 6: `search` and `delete`
- [x] Day 7: error handling

### Week 2: Polish

- [x] Day 8: split into `cli.py` and `storage.py`
- [x] Day 9: `stats`
- [x] Day 10: `pytest` tests
- [x] Day 11: type hints and `black`
- [x] Day 12: export to Markdown
- [x] Day 13: GitHub Actions
- [x] Day 14: release `v0.1.0`

## Contributing

Suggestions and issues are welcome. This is a learning project, so feedback on the code is appreciated.

## License

MIT. See [LICENSE](LICENSE).

