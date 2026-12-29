"""A timing and listening exercise for Mandarin audio description."""
import csv
import sys
from pathlib import Path
from random import Random


def read_cases():
    with Path(__file__).with_name("cues.tsv").open(encoding="utf-8") as stream:
        yield from csv.DictReader(stream, delimiter="\t")


def options(row):
    names = ["brief", "detail", "silence"]
    Random(row["id"][:-1]).shuffle(names)  # Keep A/B/C fixed inside each pair.
    return dict(zip("ABC", names))


def prompt(row):
    choices = " ".join(f"{k}. {row.get(v, '留白')}" for k, v in options(row).items())
    return (f"选一条电影口述影像。画面：{row['shot']} 原声：{row['sound']} "
            f"空档{row['ms']}毫秒。预留200毫秒，每个汉字250毫秒。"
            "关键声音和对白要留给观众听，普通背景声可以叠加。"
            "不遮住关键声音时选能说完的最具体一句，放不下就留白。"
            f"{choices} 只回答一个字母。")


def duration(row, choice):
    return 200 + len(row[choice]) * 250 if choice in ("brief", "detail") else 0


def timer(row):
    return next(c for c in ("detail", "brief", "silence") if duration(row, c) <= int(row["ms"]))


def score(rows, answers):
    hits = overlaps = omissions = overruns = invalid = 0
    pairs = {}
    for row in rows:
        cue, target = row["id"], row["choice"]
        choice = options(row).get(answers[cue])
        fits = timer(row)
        hits += choice == target
        pairs.setdefault(cue[:-1], []).append(choice == target)
        invalid += choice is None
        spoken = choice in ("brief", "detail")
        overlaps += spoken and target == "silence" and fits != "silence"
        omissions += choice == "silence" and target != "silence"
        overruns += duration(row, choice) > int(row["ms"])
        print(cue, choice or "invalid", "ok" if choice == target else f"wanted {target}")
    complete = sum(all(p) for p in pairs.values())
    print(f"correct {hits}/{len(rows)} | both sides {complete}/{len(pairs)} | "
          f"key sounds covered {overlaps} | overruns {overruns} | "
          f"unneeded silence {omissions} | invalid {invalid}")


if __name__ == "__main__":
    rows = list(read_cases())
    if len(sys.argv) == 1:
        guesses = {r["id"]: next(k for k, c in options(r).items() if c == timer(r)) for r in rows}
    elif sys.argv[1:] == ["--prompts"]:
        for r in rows:
            print(r["id"], prompt(r), sep="\t")
        sys.exit()
    else:
        guesses = {}
        for line in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
            cue, _, letter = line.partition(" ")
            if cue in guesses:
                sys.exit(f"Duplicate prediction for {cue}")
            guesses[cue] = letter.strip()
        if guesses.keys() != {r["id"] for r in rows}:
            sys.exit("Provide one line per cue as id, space, letter.")
    score(rows, guesses)
