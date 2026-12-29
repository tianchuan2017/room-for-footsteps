# Room for Footsteps · 给脚步声留个空

At 00:38 in [Seven Steps to Go](https://tianchuan2017.github.io/seven-steps/), a runner's footsteps come back. Her father has just asked where they went. A voice could fit in those two seconds. I'd like him to hear her feet.

This is a small, runnable experiment for people writing Mandarin audio description. Given a shot, a note about the soundtrack and a time window, which of two lines would you read? You can also leave the window empty.

## Try this cut

She folds her train ticket and slips it up her sleeve. You have 2.95 seconds.

* 她藏好票 · She hides the ticket.
* 她把车票折好塞进袖口 · She folds the ticket and slips it up her sleeve.
* 留白 · Let the soundtrack play.

If the air conditioner is humming, the long line fits. If a loudspeaker says the name of her stop, I want to hear where she's going. Change just the sound note and try again.

## Run the exercise

Python 3.10+ works with the standard library.

```sh
python3 room.py                       # try a clock that always fills a gap if it can
python3 room.py --prompts > prompts.tsv
python3 -m unittest
```

There are nine pairs of original, scripted scenes in [cues.tsv](cues.tsv). Five change the sound, four change the time. Each pair keeps the picture, wording and letter order fixed. The prompts contain the sound as a text note. They work without a player or an account.

The clock gets 13 of 18 cuts right and both halves of 4 of 9 pairs. It talks over all five important sound cues, even though it never runs out of time.

To try a model, give it just the prompt after the tab on each line of prompts.tsv. Save one ID, a space and the answer letter per line, for example `ticket1 C`. Run `python3 room.py answers.txt`. The script reports each decision, missed sound cues, overruns, unnecessary silences and invalid answers. A decision can have more than one problem.

## Editorial assumptions

The timing rule allows 250 ms per Han character plus a 200 ms margin per line. All candidate lines contain only Han characters. The reference choices reflect one editor's judgement. Actual reads vary. For a real cut I'd time the recorded voice and ask listeners which moments they missed. These nine examples are public development cases. A useful follow-up would hold out entire new stories.

Code and cue sheet are under the [MIT license](LICENSE). The linked film is separate.
