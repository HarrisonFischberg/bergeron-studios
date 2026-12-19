# Bergeron Studios

Public starter template for blocking a short film in C++ and Metal, then finishing it locally with FFmpeg.

[Workflow](AGENTS.md) · [Approval record](STATUS.md) · [Shot list](shots.csv) · [Reference tags](references/index.csv) · [Credit log](credits.csv)

## Start a film

Use a fresh copy for each film. For a standalone folder without an upstream remote, download the ZIP or run

```sh
git clone https://github.com/HarrisonFischberg/bergeron-studios.git
mkdir my-film
git -C bergeron-studios archive HEAD | tar -x -C my-film
cd my-film
python3 film.py check
```

Python 3.10+ is recommended. The empty template prints “Awaiting shot list”. For local rendering on macOS install Xcode Command Line Tools (`xcode-select --install`) and FFmpeg with ffprobe (`brew install ffmpeg`). Use a Metal-capable Mac for GPU rendering.

## Block and finish

Record the plan in STATUS.md and add timed rows to shots.csv. Keep private work in your own copy. The CSV files remain tracked even when media is ignored.

From graybox/ run `python3 mac_guide.py --new myfilm`, edit `films/myfilm/film.cpp`, then run `python3 mac_guide.py myfilm --info` and `python3 mac_guide.py myfilm`. Review the output in graybox/renders/. Return to the project root for the commands below.

The local [C++ Motion Guide](https://github.com/cth9191/cpp-motion-guide/tree/9756c70386311bf233a365c73ff816f6c626fe02) is pinned to that revision in graybox/. Its starter and alpine films are examples. Run `python3 graybox/mac_guide.py starter` for a free local test.

Run `python3 film.py check` to validate the shot list at 24 fps or add `--fps 30` for 30 fps. Use decimal seconds or fractions such as 1/24. Run `python3 film.py replace SCENE original.mp4 correction.mp4 new.mp4` to replace one scene in a constant-frame-rate draft. Use matching dimensions, frame rate and exact duration. A silent replacement keeps the original soundtrack. A replacement with audio replaces that interval of an existing soundtrack. ## Start a film

Use a fresh copy for each film. For a standalone folder without an upstream remote, download the ZIP or run

```sh
git clone https://github.com/HarrisonFischberg/bergeron-studios.git
mkdir my-film
git -C bergeron-studios archive HEAD | tar -x -C my-film
cd my-film
python3 film.py check
```

Python 3.10+ is recommended. The empty template prints “Awaiting shot list”. For local rendering on macOS install Xcode Command Line Tools (`xcode-select --install`) and FFmpeg with ffprobe (`brew install ffmpeg`). Use a Metal-capable Mac for GPU rendering.

## Block and finish

Record the plan in STATUS.md and add timed rows to shots.csv. Keep private work in your own copy. The CSV files remain tracked even when media is ignored.

From graybox/ run `python3 mac_guide.py --new myfilm`, edit `films/myfilm/film.cpp`, then run `python3 mac_guide.py myfilm --info` and `python3 mac_guide.py myfilm`. Review the output in graybox/renders/. Return to the project root for the commands below.

The local edit re-encodes the draft and never overwrites a file.
