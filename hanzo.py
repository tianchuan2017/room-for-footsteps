"""Try a Hanzo chat model on the Mandarin cue sheet. Python 3.9+, standard library.

    python3 hanzo.py                       # preview all requests offline
    HANZO_API_KEY=... python3 hanzo.py --run zen5 > guesses.txt
    python3 room.py guesses.txt

--run sends one request per cue and consumes API credits. The only scene data
sent is a text prompt from the public cue sheet. No audio or film is uploaded.
"""
import argparse
import json
import os
from urllib.request import Request, urlopen

import room


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true", help="send requests using Hanzo credits")
    parser.add_argument("model", nargs="?", default="zen5")
    args = parser.parse_args()
    if args.run and not os.environ.get("HANZO_API_KEY"):
        parser.error("--run requires HANZO_API_KEY")

    for row in room.read_cases():
        body = {"model": args.model,
                "messages": [{"role": "user", "content": room.prompt(row)}]}
        if not args.run:
            print(json.dumps({"id": row["id"], "body": body}, ensure_ascii=False))
            continue
        req = Request("https://api.hanzo.ai/v1/chat/completions",
                      data=json.dumps(body).encode(),
                      headers={"Authorization": "Bearer " + os.environ["HANZO_API_KEY"],
                               "Content-Type": "application/json"})
        with urlopen(req, timeout=60) as response:
            answer = json.load(response)["choices"][0]["message"]["content"]
        letter = (answer or "").strip().upper()
        print(row["id"], letter if letter in ("A", "B", "C") else "invalid", flush=True)


if __name__ == "__main__":
    main()
