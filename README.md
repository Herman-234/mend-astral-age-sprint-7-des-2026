# Astral Age Sprint: One Minute of Star Magic

[![Astral Age Sprint](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![Rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/Herman-234/mend-astral-age-sprint-7-des-2026/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![Reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/Herman-234/mend-astral-age-sprint-7-des-2026/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 60-second vertical pilot for an 80s New Age space-magic series: a hooded
traveller crosses nebula skies, chrome geometry and glowing sigils, and is
remembered at the end. Everything in it is original -- the frames are drawn
procedurally with PIL and the soundtrack is synthesized with the Python
standard library. No borrowed art, music, clips, logos or characters.

## Files

- `video.mp4` -- the entry video: 1080x1920, 60 s, H.264 + AAC.
- `keyframes.jpg` -- the 8-still sheet the judge sees, made from `video.mp4`
  with the kit's exact ffmpeg commands.
- `build_video.py` -- the program that made the video (run on the builder's
  machine: `python3 build_video.py`).
- `main.py` -- the entry program make.fun runs: it copies `keyframes.jpg` to
  the output directory as `entry.png` and prints that path.

## Run

```sh
python3 build_video.py   # writes video.mp4 and keyframes.jpg
python3 main.py          # writes entry.png to MAKEFUN_OUTPUT_DIR
```

Competition: https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c
