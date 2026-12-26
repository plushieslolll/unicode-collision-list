# unicode-collision-list

Group distinct names that collide after NFC normalization and Unicode case folding. Supply one name per line.

Requires Python 3.10+ and uses only the standard library. Reads one UTF-8 file or standard input into memory. No network requests or input file changes.

## Try it

```sh
python3 main.py example.txt
python3 main.py < example.txt
```

### Sample input

```text
Readme
README
LICENSE
Readme
```

### JSON output

```json
[
  [
    "Readme",
    "README"
  ]
]
```

Run the tests from this directory with `python3 -m unittest`. Use `python3 main.py --help` for CLI options.
