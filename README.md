# tally

A small `wc` in Python: counts lines, words and characters in text files.

```sh
python tally.py README.md tally.py
```

```text
     13      54     374 README.md
     31      79     799 tally.py
```

The columns are lines, words and characters, then the file. On a terminal the counts are coloured;
set `NO_COLOR` to any non-empty value to turn that off.

Run the tests with `python -m unittest`.

This repository is the sandbox for [CodeScope](https://github.com/maui1911/CodeScope)'s board
tutorial: its issues go through research, implementation and review on a board, each round run by
an agent.
