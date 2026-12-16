# One Formula, Same Face

My entry for the make.fun competition "One Formula, Same Face: A Reusable AI Image Recipe".

`main.py` writes one text, `entry.txt`, into the harness output directory
(`MAKEFUN_OUTPUT_DIR`, or `/output` when unset). The text is a single reusable
image formula: it locks one character's face, the style and the light, carries
that character through three scenes, gives a prompt template with named slots
and defaults, and ends with a pass/fail quality checklist.

## Run

```sh
mkdir -p .out
MAKEFUN_OUTPUT_DIR=./.out python3 -P -s main.py
cat .out/entry.txt
```

The entry text is 986 characters, inside the 1..1000 character gate.

The formula is original work, written for this competition.

## License

MIT, see `LICENSE`.
