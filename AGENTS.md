# Bergeron Studios film workflow

Read STATUS.md first. Keep one film per project folder. Use GPT-6.3 Astra for planning and coding. Ask about unclear creative choices. Show each stage for review and wait for approval. A clear request to proceed to the next stage can approve the previous one. Never infer consent to spend.

Before every paid generation, check the current provider quote for that model, duration, resolution, inputs and quantity. State the estimated credits and wait for explicit confirmation for that job. Stop if pricing is unavailable or changes. Record the estimate, approval and result in credits.csv. Retries require fresh confirmation. Never store access tokens here.

## Local production

When STATUS.md specifies local production, use the following stages in place of the cloud workflow below. Keep production assets, simulation, rendering, compositing, music, sound design and encoding on the Mac. Do not upload assets, use hosted generation or start rented compute. Keep stage approvals and versioned outputs.

1. Turn the supplied idea and references into a timed shot list using the standard fields below. For a continuous take, list timed beats within the shot. Run `python3 film.py check`.
2. Catalog supplied references locally and create any needed look tests with local tools. Review continuity, scale, materials and palette.
3. Follow the C++ blocking procedure in stage 3 below. Use the approved camera and timeline for final rendering.
4. Save a local render plan and audio cue sheet in prompts/. Test representative frames with the intended C++ and Metal lighting and materials. Measure render time and memory before estimating the full sequence.
5. Render a 480p draft locally, mix synchronized audio and retain separate music and effects tracks. Check frame count, timing and playback. Revise affected ranges locally. Render higher resolutions only on request. Preserve source, settings and reproduction steps.

## Cloud production

1. On receipt of the idea, write shots.csv and show a timed table with scene, shot, action, camera, lens and light. Include any film, palette or photo references in the creative notes. Use stable IDs and seconds from zero. Run python3 film.py check. Revise text first.
2. On “make reference images”, build a photoreal set for every character, creature and location. Use native image generation when available, otherwise Higgsfield. Keep approved anchors for face, wardrobe and color. Save labeled files under references/ and map stable tags to files and provider IDs in references/index.csv.
3. On “build the gray box”, review graybox/docs/DIRECTING.md and engine/scene.hpp inside graybox. From graybox run python3 mac_guide.py --new with a unique film name. Write films/<name>/film.cpp. Match the approved frame counts, lenses, movement and blocking. Run python3 mac_guide.py <name> --info, test individual shots with --shot N and render the full guide. Inspect cuts and each shot at start, midpoint and end. Show the silent guide from graybox/renders/. Revise locally first.
4. On “write the prompt”, save a version under prompts/. Use HappyWan by default, Seedance as an alternative. Verify model capabilities, reference limits and tag syntax. Map each image tag, list shots in order and use the guide as loose inspiration for framing, cuts, scale and timing. Allow natural motion between beats. Write a separate audio section covering dialogue, ambience, effects, music and silence.
5. On “make the draft”, verify Higgsfield MCP access and quote a 480p draft first. Show the result under renders/drafts/. For fixes, revise the cheapest relevant source first, regenerate only the flagged scene after confirmation and use FFmpeg to splice it at the approved boundaries. Verify sync, cuts and duration. Preserve prior versions. Only generate 1080p on request and after credit approval. Save masters under renders/masters/. Apply grain, grading or other edits only when requested.
