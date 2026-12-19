# Film workflow

Read STATUS.md first. Keep one film per folder. Record creative decisions and review each stage before proceeding. Keep assets and rendering local by default.

1. Fill shots.csv with stable scene and shot IDs, timing from zero, action, camera, lens and lighting. Run `python3 film.py check`.
2. Catalog local references in references/index.csv. Review continuity, scale, materials and palette.
3. Read graybox/docs/DIRECTING.md and graybox/engine/scene.hpp. From graybox run `python3 mac_guide.py --new myfilm` and edit films/myfilm/film.cpp. Match frame counts and camera movement to the shot list. Inspect the start, middle and end of each shot before rendering the guide.
4. Save a render plan and audio cue sheet under prompts/. Test representative frames and measure timing and memory before rendering a draft.
5. Review cuts, frame counts and sound sync. Keep separate music and effects tracks, versioned masters and reproduction notes.

Do not upload assets or use paid services without approval. For each paid job or retry, confirm the current quote and scope first. Record the estimate, approval and result in credits.csv. Keep credentials out of the project.
