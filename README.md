# The Resolution I Already Broke: One Funny Line

Entry for the make.fun bounty
**"The Resolution I Already Broke: One Funny Line"**
(`u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6`).

## The entry

`main.py` writes one funny line — at most 160 characters — to
`/output/entry.txt`: the New Year's resolution the writer already broke,
and how they broke it.

> I promised to wake up at 5 a.m. every day. I did it once, then my alarm and I agreed to see other people.

(105 characters, one line, ASCII only.)

## How the line was chosen

Fourteen candidate lines were drafted from scratch and mock-judged
against the judge's published criteria, in order: on-subject, instant
laugh, punchiness, relatability, originality. The obvious resolution
cliches (gym, diet, sugar, caffeine) and familiar joke shapes were
rejected. The winner has a three-beat arc — promise, once, breakup —
landing on the sharp last phrase "agreed to see other people". The
runner-up was the smoke-detector line ("My resolution was to cook at
home more. My smoke detector and I are now on a first-name basis."),
which lost on instant laugh: one static image against a story with a
turn at the end.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Requires only the Python standard library. No network, no arguments,
no side effects besides writing `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
