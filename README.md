# Bergeron Studios

[Workflow](AGENTS.md) · [Approval record](STATUS.md) · [Shot list](shots.csv) · [Reference tags](references/index.csv) · [Credit log](credits.csv)

The local [C++ Motion Guide](https://github.com/cth9191/cpp-motion-guide/tree/9756c70386311bf233a365c73ff816f6c626fe02) is pinned to that revision in graybox/. Its starter and alpine films are examples. Run `python3 graybox/mac_guide.py starter` for a free local test.

Run `python3 film.py check` to validate the shot list at 24 fps or add `--fps 30` for 30 fps. Use decimal seconds or fractions such as 1/24. Run `python3 film.py replace SCENE original.mp4 correction.mp4 new.mp4` to replace one scene in a constant-frame-rate draft. Use matching dimensions, frame rate and exact duration. A silent replacement keeps the original soundtrack. A replacement with audio replaces that interval of an existing soundtrack. The local edit re-encodes the draft and never overwrites a file.

For another project, copy AGENTS.md, README.md, film.py and the starter kit into a fresh folder, initialize the CSV headers and clear the approval record. Keep each film's assets separate.
