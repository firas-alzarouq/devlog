# devlog

A simple Python command-line tool for logging the bugs you fix and what you learn from them.

Built in public as a 14-day challenge: one small feature per day.

## Features

- [x] Save timestamped entries to a file
- [x] List all entries
- [x] Add tags to entries
- [x] Search and delete entries
- [x] Stats (total entries, streak, entries per tag)
- [ ] Export to Markdown
- [ ] Tests and CI

## Usage

```bash
python devlog.py
```

Type your entry and it is saved to `save.json` with the date and time.

Planned usage:

```bash
python devlog.py --add "fixed IndexError in search" --tag bug
python devlog.py --delete key_value
python devlog.py --list
python devlog.py --search IndexError
python devlog.py --stats
```

## Requirements

- Python 3.10+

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
- [ ] Day 11: type hints and `black`
- [ ] Day 12: export to Markdown
- [ ] Day 13: GitHub Actions
- [ ] Day 14: release `v0.1.0`

## Contributing

Suggestions and issues are welcome. This is a learning project, so feedback on the code is appreciated.

## License

MIT
